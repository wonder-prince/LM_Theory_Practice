"""Numerical and gradient checks for selected-position causal loss, on tiny CPU models."""
import copy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sft_loss import assistant_token_loss


class AssistantLossTests(unittest.TestCase):
    def setUp(self):
        import torch
        from transformers import Qwen3Config, Qwen3ForCausalLM
        torch.manual_seed(31)
        torch.set_num_threads(1)
        config = Qwen3Config(vocab_size=31, hidden_size=16, intermediate_size=32,
                             num_hidden_layers=1, num_attention_heads=2, num_key_value_heads=1,
                             head_dim=8, attention_dropout=0.0, tie_word_embeddings=True)
        self.model = Qwen3ForCausalLM(config).eval()
        self.inputs = {'input_ids': torch.tensor([[1, 3, 4, 5, 6, 7], [2, 4, 8, 9, 0, 0]]),
                       'attention_mask': torch.tensor([[1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 0, 0]]),
                       'labels': torch.tensor([[-100, -100, -100, 5, 6, 7],
                                               [-100, -100, -100, 9, -100, -100]])}

    def test_matches_full_causal_loss_and_all_parameter_gradients(self):
        import torch
        original = copy.deepcopy(self.model)
        expected = original(**self.inputs, use_cache=False).loss
        expected.backward()
        actual, output = assistant_token_loss(self.model, self.inputs, chunk_size=1)
        actual.backward()
        self.assertTrue(torch.allclose(actual, expected, atol=1e-6))
        self.assertEqual(output.logits.shape[1], 3)
        for (name, p), (_, wanted) in zip(self.model.named_parameters(), original.named_parameters()):
            with self.subTest(parameter=name):
                self.assertTrue(torch.allclose(p.grad, wanted.grad, atol=1e-6, rtol=1e-4))

    def test_accumulation_uses_total_group_tokens_with_no_double_division(self):
        import torch
        original = copy.deepcopy(self.model)
        expected = original(**self.inputs, use_cache=False).loss
        expected.backward()
        total = self.inputs['labels'].ne(-100).sum()
        observed = 0
        for index in range(2):
            batch = {key: value[index:index + 1] for key, value in self.inputs.items()}
            loss, _ = assistant_token_loss(self.model, batch, num_items_in_batch=total, chunk_size=2)
            observed += loss.detach()
            loss.backward()
        self.assertTrue(torch.allclose(observed, expected, atol=1e-6))
        for (name, p), (_, wanted) in zip(self.model.named_parameters(), original.named_parameters()):
            with self.subTest(parameter=name):
                self.assertTrue(torch.allclose(p.grad, wanted.grad, atol=1e-6, rtol=1e-4))

    def test_no_grad_validation_matches_full_loss(self):
        import torch
        with torch.no_grad():
            actual, _ = assistant_token_loss(self.model, self.inputs, chunk_size=1)
            expected = self.model(**self.inputs, use_cache=False).loss
        self.assertTrue(torch.allclose(actual, expected, atol=1e-6))


if __name__ == '__main__':
    unittest.main()
