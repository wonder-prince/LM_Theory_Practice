// 教学说明：本文件用于启动本周实验的本地网页与后端接口。
// 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

const $ = (selector, root = document) => root.querySelector(selector);
const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];
const toast = $("#toast");

function notify(message, kind = "ok") {
  toast.textContent = message;
  toast.className = `toast show ${kind === "error" ? "error" : ""}`;
  clearTimeout(window.toastTimer);
  window.toastTimer = setTimeout(() => toast.className = "toast", 4200);
}

$$('.nav-item').forEach(button => button.addEventListener('click', () => {
  $$('.nav-item').forEach(item => item.classList.remove('active'));
  $$('.panel').forEach(panel => panel.classList.remove('active'));
  button.classList.add('active');
  const panel = document.getElementById(button.dataset.target);
  panel.classList.add('active');
  $('#page-title').textContent = panel.dataset.title;
  window.scrollTo({ top: 0, behavior: 'smooth' });
  if (button.dataset.target === 'project') loadResults();
}));

async function loadStatus() {
  const dot = $('#server-dot');
  try {
    const response = await fetch('/api/status');
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    dot.className = 'status-dot ready';
    $('#server-status').textContent = '网页服务在线';
    const badge = $('#model-status');
    badge.textContent = data.inference === 'ready' ? '模型可推理' : '模型待下载';
    badge.classList.toggle('waiting', data.inference !== 'ready');
    $('#hardware-title').textContent = data.environment?.gpu || '未读取到硬件信息';
    const missing = [];
    if (!data.ollama?.executable) missing.push('Ollama');
    else if (!data.ollama?.online) missing.push('Ollama 服务');
    if (!data.ollama?.model_ready) missing.push('3.2GB Q4 模型');
    $('#hardware-detail').textContent = missing.length
      ? `网页已可用；真实推理仍需：${missing.join('、')}`
      : 'Ollama 与 Qwen2.5-VL-3B Q4 已就绪。图像与语音生成模型按需单独加载。';
    $('#vram-gauge').style.width = data.inference === 'ready' ? '100%' : '24%';
    $('#sample-count').textContent = data.sample_count;
  } catch (error) {
    dot.className = 'status-dot error';
    $('#server-status').textContent = '服务连接失败';
    $('#model-status').textContent = '不可用';
    $('#model-status').classList.add('waiting');
    $('#hardware-title').textContent = '无法读取本地环境';
    $('#hardware-detail').textContent = error.message;
  }
}

function toBase64(file) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(String(reader.result).split(',')[1]);
    reader.onerror = reject;
    reader.readAsDataURL(file);
  });
}

async function makePayload(workspace) {
  const uploads = [];
  const fileInput = $('input[type="file"]', workspace);
  for (const file of (fileInput?.files || [])) {
    uploads.push({ name: file.name, mime: file.type || 'application/octet-stream', data_base64: await toBase64(file) });
  }
  const defaultSamples = (workspace.dataset.samples || '')
    .split(',')
    .map(item => item.trim())
    .filter(Boolean);
  return {
    lab: workspace.dataset.lab,
    prompt: $('textarea', workspace).value.trim(),
      // 选择了本地文件时，用上传内容替换课堂样例，避免仍然依赖 poster.png 等默认文件。
      sample_files: uploads.length ? [] : defaultSamples,
      uploads
    };
}

$$('.workspace[data-lab]').forEach(workspace => {
  $('.run', workspace).addEventListener('click', async event => {
    const button = event.currentTarget;
    const output = $('.output-side', workspace);
    const state = $('.output-head em', output);
    const pre = $('pre', output);
    button.disabled = true;
    // 选择文件本身不会清空上一轮回答；只有再次点击运行后才切换为分析状态。
    state.textContent = '分析中';
    pre.textContent = '正在分析所选视觉输入…';
    try {
      const payload = await makePayload(workspace);
      if (!payload.prompt) throw new Error('请输入任务指令。');
      const response = await fetch('/api/infer', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(payload)});
      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || `请求失败：HTTP ${response.status}`);
      pre.textContent = data.response || '模型没有返回文本。';
      state.textContent = `${Number(data.elapsed_seconds).toFixed(2)} s · 实际输入：${(data.sources || []).join('、')}`;
      notify(`真实推理已保存：${data.record_file}`);
      loadResults();
    } catch (error) {
      pre.textContent = `运行失败：${error.message}`;
      state.textContent = '运行失败';
      notify(error.message, 'error');
    } finally { button.disabled = false; }
  });
});

// 两个示例按钮只负责替换输入文本，便于用同一组参数重复比较。
$$('.generation-workspace .example').forEach(button => {
  button.addEventListener('click', event => {
    const workspace = event.currentTarget.closest('.generation-workspace');
    $('textarea', workspace).value = event.currentTarget.dataset.example;
  });
});

$$('.generation-workspace').forEach(workspace => {
  $('.run-generation', workspace).addEventListener('click', async event => {
    const button = event.currentTarget;
    const kind = workspace.dataset.generation;
    const output = $('.output-side', workspace);
    const state = $('.output-head em', output);
    const placeholder = $('.media-placeholder', output);
    const text = $('textarea', workspace).value.trim();
    button.disabled = true;
    state.textContent = '生成中';
    placeholder.textContent = kind === 'image' ? '正在逐步生成视觉 token…' : '正在合成语音波形…';
    placeholder.hidden = false;
    try {
      if (!text) throw new Error(kind === 'image' ? '请输入图像提示词。' : '请输入待合成文字。');
      const payload = kind === 'image'
        ? {prompt: text, seed: Number($('.seed-input', workspace).value || 42)}
        : {text, length_scale: Number($('.speed-input', workspace).value || 1)};
      const response = await fetch(`/api/generate/${kind}`, {
        method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(payload)
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || `请求失败：HTTP ${response.status}`);
      if (kind === 'image') {
        const image = $('.generated-image', output);
        image.src = `${data.asset_url}?t=${Date.now()}`;
        image.hidden = false;
      } else {
        const audio = $('.generated-audio', output);
        audio.src = `${data.asset_url}?t=${Date.now()}`;
        audio.hidden = false;
        audio.load();
      }
      placeholder.hidden = true;
      state.textContent = `${Number(data.elapsed_seconds).toFixed(2)} s · ${data.device}`;
      notify(`生成结果已保存：${data.output_file}`);
    } catch (error) {
      placeholder.textContent = `运行失败：${error.message}`;
      state.textContent = '运行失败';
      notify(error.message, 'error');
    } finally { button.disabled = false; }
  });
});

async function loadResults() {
  try {
    const response = await fetch('/api/results');
    const data = await response.json();
    const records = data.records || [];
    $('#result-count').textContent = records.length;
    $('#result-body').innerHTML = records.length ? records.map(row => `
      <tr><td>${escapeHtml(row.lab || '-')}</td><td>${escapeHtml((row.sources || []).join(', '))}</td>
      <td>${numberOrDash(row.seconds)}</td><td>${row.response_chars ?? '-'}</td></tr>
    `).join('') : '<tr><td colspan="4">尚无真实推理记录</td></tr>';
  } catch (error) { notify(`结果读取失败：${error.message}`, 'error'); }
}

function escapeHtml(value) { const node = document.createElement('span'); node.textContent = String(value); return node.innerHTML; }
function numberOrDash(value) { return Number.isFinite(Number(value)) ? Number(value).toFixed(2) : '-'; }

$('#refresh-results').addEventListener('click', loadResults);
loadStatus();
loadResults();
