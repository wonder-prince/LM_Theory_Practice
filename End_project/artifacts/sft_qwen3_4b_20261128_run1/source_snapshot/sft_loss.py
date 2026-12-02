"""Exact causal loss on supervised positions, without prompt-sized vocabulary logits."""


def assistant_token_loss(model, inputs, num_items_in_batch=None, chunk_size=128):
    import torch
    from torch.nn import functional as F
    from torch.utils.checkpoint import checkpoint

    labels = inputs['labels']
    if labels[:, 0].ne(-100).any():
        raise ValueError('首个token必须被mask，以保持梯度累积token计数一致')
    shifted = labels[:, 1:]
    positions = shifted.ne(-100).any(dim=0).nonzero(as_tuple=True)[0]
    if positions.numel() == 0:
        raise ValueError('没有可监督的助手token')
    targets = shifted[:, positions]
    outputs = model(**{key: value for key, value in inputs.items() if key != 'labels'},
                    logits_to_keep=positions, use_cache=False)

    def chunk_loss(logits, wanted):
        return F.cross_entropy(logits.float().reshape(-1, logits.shape[-1]),
                               wanted.reshape(-1), ignore_index=-100, reduction='sum')

    # Checkpoint only CE so its FP32 vocabulary-sized intermediates are recomputed
    # per chunk on backward. Full tool history still passes through the transformer.
    loss = outputs.logits.new_zeros((), dtype=torch.float32)
    for start in range(0, positions.numel(), chunk_size):
        logits = outputs.logits[:, start:start + chunk_size]
        wanted = targets[:, start:start + chunk_size]
        if torch.is_grad_enabled() and logits.requires_grad:
            loss = loss + checkpoint(chunk_loss, logits, wanted, use_reentrant=False)
        else:
            loss = loss + chunk_loss(logits, wanted)
    denominator = num_items_in_batch if num_items_in_batch is not None else targets.ne(-100).sum()
    loss = loss / torch.as_tensor(denominator, device=loss.device).clamp_min(1)
    outputs.loss = loss
    return loss, outputs
