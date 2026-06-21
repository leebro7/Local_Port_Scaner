INDEX_HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>本地端口扫描器</title>
<style>
  :root {
    --bg: #0a0e17;
    --card: #111827;
    --border: #1f2937;
    --text: #e5e7eb;
    --text-dim: #9ca3af;
    --accent: #06b6d4;
    --accent-dim: #0891b2;
    --green: #22c55e;
    --red: #ef4444;
    --yellow: #eab308;
    --blue: #3b82f6;
  }
  * { margin:0; padding:0; box-sizing:border-box; }
  body {
    font-family: -apple-system, 'Segoe UI', system-ui, monospace;
    background: var(--bg);
    color: var(--text);
    min-height: 100vh;
    padding: 20px;
  }
  .container {
    max-width: 1200px;
    margin: 0 auto;
  }
  .topbar-brand {
    text-align: center;
    padding: 18px 0 10px;
  }
  .topbar-brand .logo {
    font-size: 1.6rem;
    font-weight: 700;
    background: linear-gradient(135deg, var(--accent), var(--accent-dim));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }
  header {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: center;
    gap: 12px;
    padding: 12px 0;
    border-bottom: 1px solid var(--border);
    margin-bottom: 24px;
  }
  .topbar-center {
    flex: 1 1 auto;
    min-width: 260px;
    display: flex;
    justify-content: center;
  }
  .topbar-right {
    flex: 0 0 auto;
  }
  .card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 20px 24px;
    margin-bottom: 20px;
  }
  .card-title {
    font-size: 0.9rem;
    font-weight: 600;
    color: var(--text-dim);
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-bottom: 16px;
  }
  .row {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    align-items: end;
  }
  .field {
    display: flex;
    flex-direction: column;
    gap: 4px;
  }
  .field label {
    font-size: 0.75rem;
    color: var(--text-dim);
    font-weight: 500;
  }
  .field input, .field select {
    background: #1a2332;
    border: 1px solid var(--border);
    border-radius: 6px;
    color: var(--text);
    padding: 8px 12px;
    font-size: 0.85rem;
    font-family: inherit;
    outline: none;
    transition: border-color 0.2s;
    min-width: 80px;
  }
  .field input:focus, .field select:focus {
    border-color: var(--accent);
  }
  .field input[type="number"] { width: 110px; }
  .field input[type="text"] { width: 160px; }

  .btn {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 8px 18px;
    border-radius: 6px;
    border: none;
    font-size: 0.85rem;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.2s;
    font-family: inherit;
  }
  .btn-primary {
    background: linear-gradient(135deg, var(--accent), var(--accent-dim));
    color: #000;
  }
  .btn-primary:hover:not(:disabled) {
    filter: brightness(1.15);
    transform: translateY(-1px);
  }
  .btn-primary:disabled {
    opacity: 0.4;
    cursor: not-allowed;
  }
  .btn-secondary {
    background: #1a2332;
    color: var(--text);
    border: 1px solid var(--border);
  }
  .btn-secondary:hover:not(:disabled) {
    background: #1f2937;
  }
  .btn-danger {
    background: var(--red);
    color: #fff;
  }
  .btn-danger:hover:not(:disabled) {
    filter: brightness(1.1);
  }
  .btn-sm {
    padding: 5px 12px;
    font-size: 0.78rem;
  }
  .btn-sort {
    background: #1a2332;
    color: var(--text-dim);
    border: 1px solid var(--border);
    padding: 5px 10px;
    font-size: 0.75rem;
    border-radius: 6px;
    cursor: pointer;
    transition: all 0.2s;
    font-family: inherit;
    display: inline-flex;
    align-items: center;
    gap: 3px;
  }
  .btn-sort:hover { color: var(--text); background: #1f2937; }
  .btn-sort.active {
    background: rgba(6,182,212,0.12);
    color: var(--accent);
    border-color: var(--accent);
  }
  .sort-bar {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    margin-left: 6px;
  }
  .sort-label {
    font-size: 0.72rem;
    color: var(--text-dim);
    margin-right: 2px;
    white-space: nowrap;
  }

  /* 进度条 */
  .progress-wrap {
    margin-top: 12px;
  }
  .progress-bar {
    height: 6px;
    background: #1a2332;
    border-radius: 3px;
    overflow: hidden;
    margin-bottom: 6px;
  }
  .progress-fill {
    height: 100%;
    background: linear-gradient(90deg, var(--accent), var(--green));
    border-radius: 3px;
    transition: width 0.3s ease;
    width: 0%;
  }
  .progress-text {
    font-size: 0.78rem;
    color: var(--text-dim);
    display: flex;
    justify-content: space-between;
  }

  /* 结果网格 */
  .result-summary {
    display: flex;
    gap: 24px;
    margin-bottom: 16px;
    flex-wrap: wrap;
  }
  .stat {
    text-align: center;
  }
  .stat-value {
    font-size: 1.8rem;
    font-weight: 700;
    line-height: 1;
  }
  .stat-label {
    font-size: 0.7rem;
    color: var(--text-dim);
    margin-top: 2px;
  }
  .stat.open .stat-value { color: var(--green); }
  .stat.closed .stat-value { color: var(--text-dim); }
  .stat.total .stat-value { color: var(--accent); }

  .port-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
    gap: 12px;
    max-height: 500px;
    overflow-y: auto;
    padding: 4px 2px;
  }
  .port-grid::-webkit-scrollbar { width: 5px; }
  .port-grid::-webkit-scrollbar-thumb { background: var(--border); border-radius: 3px; }
  @media (max-width: 640px) {
    .port-grid { grid-template-columns: 1fr; }
  }

  .port-card {
    background: #0f1729;
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 14px 16px;
    transition: border-color 0.2s, transform 0.15s, opacity 0.15s;
    cursor: grab;
    position: relative;
    overflow: hidden;
  }
  .port-card:hover {
    border-color: var(--accent);
    transform: translateY(-1px);
  }
  .port-card.dragging {
    opacity: 0.4;
    cursor: grabbing;
  }
  .port-card.drag-over {
    border-color: var(--accent);
    box-shadow: 0 0 0 2px rgba(6,182,212,0.2);
  }
  .port-card .card-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 8px;
  }
  .port-card .port-num {
    font-size: 1.2rem;
    font-weight: 700;
    font-family: 'SF Mono', 'Fira Code', monospace;
    color: #fff;
  }
  .port-card .port-tag {
    font-size: 0.65rem;
    padding: 2px 10px;
    border-radius: 20px;
    font-weight: 600;
  }
  .tag-open { background: rgba(34,197,94,0.15); color: var(--green); }
  .tag-closed { background: rgba(239,68,68,0.12); color: var(--red); }
  .tag-web { background: rgba(59,130,246,0.15); color: var(--blue); }
  .tag-protocol { background: rgba(6,182,212,0.15); color: var(--accent); }
  .tag-banner { background: rgba(234,179,8,0.12); color: var(--yellow); }

  .port-card .card-service {
    font-size: 0.8rem;
    color: var(--text-dim);
    margin-bottom: 6px;
  }
  .port-card .card-detail {
    font-size: 0.75rem;
    color: var(--text-dim);
    line-height: 1.5;
    word-break: break-all;
  }
  .port-card .card-detail .label {
    color: var(--accent);
    opacity: 0.7;
  }
  .port-card .card-web-title {
    font-size: 0.82rem;
    color: var(--green);
    font-weight: 500;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .port-card .card-web-status {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    font-size: 0.72rem;
    padding: 2px 8px;
    border-radius: 4px;
    background: rgba(59,130,246,0.1);
    color: var(--blue);
  }
  .port-card .card-banner {
    font-size: 0.72rem;
    color: var(--yellow);
    max-height: 40px;
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .port-card .card-error {
    font-size: 0.72rem;
    color: var(--red);
  }
  .port-grid-empty {
    grid-column: 1 / -1;
    text-align: center;
    padding: 40px;
    color: var(--text-dim);
  }

  /* AI 分析 */
  .analysis-content {
    white-space: pre-wrap;
    line-height: 1.7;
    font-size: 0.9rem;
  }
  .analysis-content h1, .analysis-content h2, .analysis-content h3 {
    color: var(--accent);
    margin: 12px 0 6px;
  }
  .analysis-content strong { color: var(--green); }
  .model-status {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    font-size: 0.75rem;
    padding: 3px 10px;
    border-radius: 20px;
  }
  .model-online { background: rgba(34,197,94,0.12); color: var(--green); border: 1px solid rgba(34,197,94,0.2); }
  .model-offline { background: rgba(239,68,68,0.12); color: var(--red); border: 1px solid rgba(239,68,68,0.2); }

  .loading-dots::after {
    content: '';
    animation: dots 1.5s steps(4, end) infinite;
  }
  @keyframes dots {
    0% { content: ''; }
    25% { content: '.'; }
    50% { content: '..'; }
    75% { content: '...'; }
  }

  .flex { display: flex; }
  .gap-2 { gap: 8px; }
  .items-center { align-items: center; }
  .mt-2 { margin-top: 8px; }
  .mt-3 { margin-top: 16px; }
  .mb-2 { margin-bottom: 8px; }
  .hidden { display: none !important; }

  .filter-select { background:#1a2332;border:1px solid var(--border);color:var(--text);padding:2px 6px;border-radius:4px;font-size:0.75rem; }

  /* ── 顶栏 ── */
  .topbar {
    display: flex; align-items: center; gap: 16px;
    padding: 12px 0; border-bottom: 1px solid var(--border); margin-bottom: 16px;
    flex-wrap: wrap;
  }
  .topbar .logo { font-size:1.3rem; font-weight:700; color:#fff; white-space:nowrap; }
  .topbar-center { flex:1; min-width:260px; }
  .topbar-right { white-space:nowrap; }

  /* ── 搜索框 ── */
.search-box {
    background: var(--card); border: 1px solid var(--border); border-radius: 10px;
    overflow: hidden; min-width: 80%;
  }
  .search-tabs { display: flex; border-bottom: 1px solid var(--border); }
  .stab {
    flex:1; padding: 6px 4px; border:none; background:transparent;
    color:var(--text-dim); font-size:0.75rem; font-weight:500; cursor:pointer;
    transition: all 0.15s; font-family:inherit;
  }
  .stab:hover { color:var(--text); background:rgba(255,255,255,0.03); }
  .stab.active { color:var(--accent); background:rgba(6,182,212,0.08); box-shadow:inset 0 -2px 0 var(--accent); }
  .search-input-row {
    display: flex; align-items: center; gap: 4px; padding: 6px 8px;
  }
  .search-input-row input {
    flex:1; background:transparent; border:none; color:var(--text);
    font-size:0.9rem; padding:6px 8px; outline:none; font-family:inherit;
  }
  .search-input-row input::placeholder { color:var(--text-dim); opacity:0.6; }

  /* ── 快捷链接 ── */
  .quick-links {
    display: flex; gap: 8px; margin-bottom: 16px; flex-wrap: wrap;
  }
  .ql-item {
    display: inline-flex; align-items: center; gap: 5px;
    padding: 8px 16px; border-radius: 8px;
    background: var(--card); border: 1px solid var(--border);
    color: var(--text); font-size:0.85rem; font-weight:500;
    text-decoration: none; transition: all 0.15s;
  }
  .ql-item:hover {
    border-color: var(--accent); background: rgba(6,182,212,0.06); transform: translateY(-1px);
  }

  /* ── 扫描器卡片（折叠） ── */
  .scanner-card { padding: 0; overflow: hidden; }
  .scanner-header {
    display: flex; align-items: center; justify-content: space-between;
    padding: 14px 20px; cursor:pointer; user-select:none;
    font-weight:600; font-size:0.95rem; color:var(--text);
    transition: background 0.15s;
  }
  .scanner-header:hover { background:rgba(255,255,255,0.02); }
  .toggle-icon { font-size:0.75rem; color:var(--text-dim); }
  .scanner-body { padding: 0 20px 20px; border-top: 1px solid var(--border); }

  .config-row {
    display: flex; flex-wrap: wrap; gap: 10px; align-items: end; padding-top: 16px;
  }
  .config-row .field label { font-size:0.7rem; color:var(--text-dim); display:block; margin-bottom:2px; }
  .config-row .field input {
    background:#1a2332; border:1px solid var(--border); border-radius:6px;
    color:var(--text); padding:6px 10px; font-size:0.82rem; font-family:inherit; outline:none;
  }
  .config-row .field input:focus { border-color:var(--accent); }
  .config-row .field input[type="number"] { width:90px; }
  .config-row .field input[type="text"] { width:130px; }

  .port-num-link {
    font-size:1.2rem; font-weight:700; font-family:'SF Mono','Fira Code',monospace;
    color:var(--accent); text-decoration:none; transition:color 0.15s;
  }
  .port-num-link:hover { color:#fff; text-decoration:underline; }

  .flex-wrap { flex-wrap: wrap; }

  /* ── 侧边悬浮搜索窗 ── */
  .side-toggle {
    position:fixed; right:0; top:50%; transform:translateY(-50%);
    z-index:999; cursor:pointer;
    background:var(--accent); color:#000; font-size:1.2rem;
    width:36px; height:50px; display:flex; align-items:center; justify-content:center;
    border-radius:8px 0 0 8px;
    box-shadow:0 2px 8px rgba(0,0,0,0.3);
    transition:all 0.2s;
  }
  .side-toggle:hover { width:40px; background:#22d3ee; }

  .side-panel {
    position:fixed; right:0; top:0; z-index:1000;
    width:360px; max-width:90vw; height:100vh;
    background:var(--card); border-left:1px solid var(--border);
    display:flex; flex-direction:column;
    box-shadow:-4px 0 20px rgba(0,0,0,0.4);
    animation:slideIn 0.25s ease;
  }
  @keyframes slideIn { from { transform:translateX(100%); } to { transform:translateX(0); } }

  .side-header {
    display:flex; align-items:center; justify-content:space-between;
    padding:14px 16px; border-bottom:1px solid var(--border);
    font-weight:600; font-size:0.9rem;
  }
  .side-body { flex:1; overflow-y:auto; padding:12px 16px; }
  .side-body::-webkit-scrollbar { width:4px; }
  .side-body::-webkit-scrollbar-thumb { background:var(--border); border-radius:2px; }

  .side-section { margin-bottom:12px; }
  .side-label {
    display:block; font-size:0.72rem; color:var(--text-dim); margin-bottom:4px; font-weight:500;
  }
  .side-input {
    width:100%; background:#1a2332; border:1px solid var(--border); border-radius:6px;
    color:var(--text); padding:8px 10px; font-size:0.82rem; font-family:inherit; outline:none;
  }
  .side-input:focus { border-color:var(--accent); }

  .side-results {
    max-height:280px; overflow-y:auto; display:flex; flex-direction:column; gap:4px;
  }
  .side-results::-webkit-scrollbar { width:3px; }
  .side-results::-webkit-scrollbar-thumb { background:var(--border); border-radius:2px; }

  .side-result-item {
    display:flex; align-items:center; gap:8px;
    padding:6px 8px; border-radius:6px; font-size:0.78rem;
    background:rgba(255,255,255,0.02); cursor:pointer;
    transition:background 0.12s; text-decoration:none; color:var(--text);
  }
  .side-result-item:hover { background:rgba(6,182,212,0.08); }
  .side-result-item .sr-port { font-weight:600; font-family:'SF Mono',monospace; color:var(--accent); min-width:45px; }
  .side-result-item .sr-name { flex:1; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; color:var(--text-dim); }
  .side-result-item .sr-badge { font-size:0.6rem; padding:1px 6px; border-radius:3px; background:rgba(34,197,94,0.12); color:var(--green); }
  .side-result-item .sr-link { color:var(--accent); font-size:0.7rem; }
  .side-empty { text-align:center; padding:20px; color:var(--text-dim); font-size:0.8rem; }

  .side-divider { height:1px; background:var(--border); margin:12px 0; }

  .side-rag-answer {
    margin-top:6px; padding:8px 10px; border-radius:6px;
    background:#1a2332; border:1px solid var(--border);
    font-size:0.78rem; line-height:1.5; white-space:pre-wrap; display:none;
  }

  /* ── 左侧 AI 对话悬浮窗 ── */
  .chat-toggle {
    position:fixed; left:0; top:50%; transform:translateY(-50%);
    z-index:999; cursor:pointer;
    background:var(--blue); color:#fff; font-size:1.2rem;
    width:36px; height:50px; display:flex; align-items:center; justify-content:center;
    border-radius:0 8px 8px 0;
    box-shadow:2px 0 8px rgba(0,0,0,0.3);
    transition:all 0.2s;
  }
  .chat-toggle:hover { width:40px; background:#60a5fa; }

  .chat-panel {
    position:fixed; left:0; top:0; z-index:1000;
    width:360px; max-width:90vw; height:100vh;
    background:var(--card); border-right:1px solid var(--border);
    display:flex; flex-direction:column;
    box-shadow:4px 0 20px rgba(0,0,0,0.4);
    animation:slideInLeft 0.25s ease;
  }
  @keyframes slideInLeft { from { transform:translateX(-100%); } to { transform:translateX(0); } }

  .public-ip-warning {
    background: rgba(239, 68, 68, 0.1);
    border: 1px solid rgba(239, 68, 68, 0.3);
    border-radius: 8px;
    padding: 10px 14px;
    margin-bottom: 12px;
    font-size: 0.8rem;
    color: var(--red);
    display: none;
  }
  .public-ip-warning strong { font-size: 0.82rem; }

  .env-warning {
    background: rgba(234, 179, 8, 0.08);
    border: 1px solid rgba(234, 179, 8, 0.25);
    border-radius: 8px;
    padding: 10px 14px;
    margin-bottom: 12px;
    font-size: 0.8rem;
    color: var(--yellow);
    display: none;
  }
  .env-warning code {
    background: #1a2332;
    padding: 1px 6px;
    border-radius: 4px;
    color: var(--text);
  }

  /* ── footer ── */
  .footer {
    text-align: center;
    padding: 16px 0 8px;
    font-size: 0.72rem;
    color: var(--text-dim);
    border-top: 1px solid var(--border);
    margin-top: 24px;
  }
  .footer span { color: var(--accent); font-weight: 500; }

  @media (max-width: 640px) {
    .row { flex-direction: column; align-items: stretch; }
    .field input[type="number"] { width: 100%; }
    .field input[type="text"] { width: 100%; }
    .topbar { flex-direction: column; align-items: stretch; }
    .topbar-center { min-width:0; }
    .config-row .field input[type="number"] { width:100%; }
    .config-row .field input[type="text"] { width:100%; }
  }
</style>
</head>
<body>
<div class="container">

<!-- ====== 环境配置警告 ====== -->
<div id="envWarning" class="env-warning">
  <div style="display:flex;justify-content:space-between;align-items:start;gap:8px;">
    <div style="flex:1">
      <strong>⚠️ API 服务未就绪</strong><br>
      请先在项目根目录创建 <code>.env</code> 文件，并配置 <code>LOCAL_MODEL_URL</code>、<code>LOCAL_MODEL_NAME</code>、<code>LOCAL_API_KEY</code>。
      参考示例：<code>cp .env.example .env</code>。
    </div>
    <button class="btn btn-secondary btn-sm" onclick="$('envWarning').style.display='none'" style="flex-shrink:0;">✕</button>
  </div>
  <div style="margin-top:8px;">
    <button class="btn btn-secondary btn-sm" onclick="dismissEnvWarning()" style="font-size:0.72rem;padding:3px 10px;">不再显示</button>
  </div>
</div>

<script>
function dismissEnvWarning() {
  try { localStorage.setItem('envWarningDismissed', '1'); } catch(e) {}
  var el = $('envWarning');
  if (el) el.style.display = 'none';
}
(function(){
  try {
    if (localStorage.getItem('envWarningDismissed') === '1') {
      var el = $('envWarning');
      if (el) el.style.display = 'none';
    }
  } catch(e) {}
})();
</script>

<!-- ====== 公开IP警告 ====== -->
<div id="publicIpWarning" class="public-ip-warning">
  <strong>⚠️ 公开暴露风险：</strong>
  此服务监听 <code>0.0.0.0:5000</code>，公网可直接访问。暴露远程管理协议（SSH/RDP/VNC）端口会增加攻击面，请务必使用防火墙或反向代理限制访问。
</div>

<div id="searchEngineToast" style="display:none;position:fixed;top:60px;left:50%;transform:translateX(-50%);background:var(--accent);color:#000;padding:6px 16px;border-radius:20px;font-size:0.8rem;font-weight:600;z-index:9999;pointer-events:none;box-shadow:0 4px 12px rgba(0,0,0,0.3);">✅ 已设为默认</div>

<!-- ====== AI提醒 ====== -->
<div id="aiTip" style="display:none;background:rgba(239,68,68,0.08);border:1px solid rgba(239,68,68,0.2);border-radius:8px;padding:10px 14px;margin-bottom:12px;font-size:0.8rem;color:var(--red);">
  <strong>🔴 当前为公网模式：</strong> 端口扫描器和AI分析界面已在公网开放。请确认远程协议探测仅针对授权目标，并关闭不必要的远程访问端口。
</div>

<!-- ====== 顶栏 ====== -->
<div style="text-align:center;padding:14px 0 8px;border-bottom:1px solid var(--border);margin-bottom:16px;">
  <span class="logo" style="font-size:1.5rem;font-weight:700;background:linear-gradient(135deg, var(--accent), var(--accent-dim));-webkit-background-clip:text;-webkit-text-fill-color:transparent;">🏠 <span id="siteName">NavHome</span></span>
</div>
<header class="topbar">
  <div class="topbar-center">
    <div class="search-box">
<div id="searchTabs"></div>
      <div class="search-input-row">
        <input type="text" id="searchQ" placeholder="输入关键词搜索..." onkeydown="if(event.key==='Enter')doSearch()">
        <button class="btn btn-primary btn-sm" onclick="doSearch()">🔍</button>
      </div>
    </div>
  </div>
  <div class="topbar-right">
    <span id="modelStatus" class="model-status model-offline">⚪ 模型</span>
  </div>
</header>

<!-- ====== 快捷链接 ====== -->
<section class="quick-links" id="quickLinks"></section>

<!-- ====== 端口扫描器（可折叠） ====== -->
<div class="card scanner-card">
  <div class="scanner-header" onclick="toggleScanner()">
    <span>🔍 端口扫描器</span>
    <span id="scannerToggle" class="toggle-icon">▼</span>
  </div>
  <div id="scannerBody" class="scanner-body">

    <div class="config-row">
      <div class="field"><label>目标主机</label><input type="text" id="host" value="192.168.1.4"></div>
      <div class="field"><label>起始</label><input type="number" id="startPort" value="200" min="1" max="65535"></div>
      <div class="field"><label>结束</label><input type="number" id="endPort" value="65535" min="1" max="65535"></div>
      <div class="field"><label>超时(s)</label><input type="number" id="timeout" value="0.3" step="0.1" min="0.1" max="5"></div>
      <div class="field"><label>并发</label><input type="number" id="workers" value="500" step="50" min="10" max="2000"></div>
      <div class="field" style="align-self:end">
        <button class="btn btn-primary btn-sm" onclick="startScan()" id="btnScan">▶ 扫描</button>
        <button class="btn btn-secondary btn-sm" onclick="stopScan()" id="btnStop" disabled>⏹</button>
      </div>
      <div class="field" style="align-self:end">
        <button class="btn btn-secondary btn-sm" onclick="deltaScan()" id="btnDelta" title="只重检上次开放的端口 + 快速扫新端口">🔄 增量</button>
      </div>
      <div class="field" style="align-self:end">
        <button class="btn btn-secondary btn-sm" onclick="setRange(1,65535)" title="1-65535 所有端口">完整</button>
        <button class="btn btn-secondary btn-sm" onclick="setRange(200,10000)" title="常用范围">常用</button>
        <button class="btn btn-secondary btn-sm" onclick="setRange(200,5000)">快速</button>
      </div>
    </div>

    <div id="progressCard" style="display:none" class="mt-2">
      <div class="progress-bar"><div class="progress-fill" id="progressFill"></div></div>
      <div class="progress-text"><span id="progressLabel">扫描中...</span><span id="progressCount">0 / 0</span></div>
    </div>

    <div id="resultCard" style="display:none">
      <div class="flex items-center gap-2 mt-2 mb-2 flex-wrap">
        <div class="result-summary" id="resultSummary"></div>
        <span style="flex:1"></span>
        <span style="font-size:0.75rem;color:var(--text-dim)" id="scanTimeInfo"></span>
      </div>
      <div id="savedInfo" class="saved-info" style="display:none;font-size:0.72rem;color:var(--text-dim);margin-bottom:8px">
        📦 上次扫描结果已恢复
      </div>
      <div class="flex items-center gap-2 mb-2 flex-wrap">
        <button class="btn btn-primary btn-sm" onclick="probeAllWeb()" id="btnProbe">🌐 探测 Web</button>
        <button class="btn btn-secondary btn-sm" onclick="analyzeWithAI()" id="btnAnalyze">🤖 AI 分析</button>
        <span id="probeStatus" style="font-size:0.78rem;color:var(--text-dim)"></span>
        <span style="flex:1"></span>
        <select id="filterSelect" onchange="renderGrid()">
          <option value="all">全部</option>
          <option value="open">仅开放</option>
          <option value="web">仅 Web</option>
        </select>
        <div class="sort-bar">
          <span class="sort-label">排序:</span>
          <button class="btn-sort" id="sortPortAsc" onclick="sortPorts('port','asc')" title="端口正序">端口↑</button>
          <button class="btn-sort" id="sortPortDesc" onclick="sortPorts('port','desc')" title="端口倒序">端口↓</button>
          <button class="btn-sort" id="sortNameAsc" onclick="sortPorts('name','asc')" title="服务名 A-Z">名称↑</button>
          <button class="btn-sort" id="sortNameDesc" onclick="sortPorts('name','desc')" title="服务名 Z-A">名称↓</button>
        </div>
      </div>
      <div class="port-grid" id="resultGrid">
        <div class="port-grid-empty">暂无数据<br><span style="font-size:0.7rem">扫描完成后将在此显示</span></div>
      </div>
    </div>

    <div id="analysisCard" style="display:none" class="mt-2">
      <div class="flex items-center gap-2 mb-2">
        <span style="font-weight:600;font-size:0.85rem">🧠 AI 安全分析</span>
        <span style="font-size:0.7rem;color:var(--text-dim)">by 本地模型</span>
        <span style="flex:1"></span>
        <button class="btn btn-secondary btn-sm" onclick="$('analysisCard').style.display='none'">✕</button>
      </div>
      <div id="analysisLoading" style="color:var(--text-dim);font-size:0.9rem">AI 分析中<span class="loading-dots"></span></div>
      <div id="analysisError" class="hidden" style="color:var(--red);font-size:0.9rem">
        <span id="analysisErrorText"></span><br>
        <button class="btn btn-secondary btn-sm mt-2" onclick="analyzeWithAI()">🔄 重试分析</button>
      </div>
      <div id="analysisContent" class="analysis-content hidden"></div>
    </div>

  </div>
</div>

</div>
</div><!-- /container -->

<!-- ====== 侧边悬浮搜索窗 ====== -->
<div id="sideToggle" class="side-toggle" onclick="toggleSidePanel()">🔍</div>

<div id="sidePanel" class="side-panel hidden">
  <div class="side-header">
    <span>🔍 端口检索</span>
    <button class="btn btn-secondary btn-sm" onclick="toggleSidePanel()">✕</button>
  </div>

  <div class="side-body">

    <div class="side-section">
      <label class="side-label">🔎 搜索端口 / 服务 / 标题</label>
      <input type="text" id="sideSearch" class="side-input" placeholder="输入端口号、服务名或页面标题..." oninput="filterPorts()">
    </div>

    <div class="side-results" id="sideResults">
      <div class="side-empty">暂未扫描</div>
    </div>

    <div class="side-divider"></div>

<div class="side-section">
  <label class="side-label">🔖 快捷入口（YAML配置）</label>
  <div id="yamlLinks" class="side-results">
    <div class="side-empty">加载中...</div>
  </div>
</div>

    <div class="side-section">
      <label class="side-label">🧠 AI 检索（基于已发现的服务）</label>
      <input type="text" id="sideRag" class="side-input" placeholder="问关于这些服务的问题..." onkeydown="if(event.key==='Enter')sideRagSearch()">
      <button class="btn btn-primary btn-sm" onclick="sideRagSearch()" id="btnSideRag" style="width:100%;margin-top:6px">检索</button>
      <div id="sideRagAnswer" class="side-rag-answer"></div>
    </div>

  </div>
</div>

<!-- ====== 左侧 AI 对话悬浮窗 ====== -->
<div id="chatToggle" class="chat-toggle" onclick="toggleChat()">💬</div>

<div id="chatPanel" class="chat-panel hidden">
  <div class="chat-header">
    <span>💬 AI 对话</span>
    <button class="btn btn-secondary btn-sm" onclick="toggleChat()">✕</button>
  </div>
  <div class="chat-body" id="chatBody">
    <div class="chat-msg chat-ai">👋 你好！有什么想问的？</div>
  </div>
  <div class="chat-foot">
    <input type="text" id="chatInput" placeholder="输入问题..." onkeydown="if(event.key==='Enter')doChat()">
    <button class="btn btn-primary btn-sm" onclick="doChat()" id="btnChat">发送</button>
  </div>
</div>

<script>
var scanId = null, scanPollTimer = null, openPortList = [], probeResults = {}, scanStartTime = 0, scannerOpen = true;
function $(id) { return document.getElementById(id); }
function setBtnScan(en) { $('btnScan').disabled = !en; $('btnStop').disabled = en; }

function toggleScanner() {
  scannerOpen = !scannerOpen;
  $('scannerBody').style.display = scannerOpen ? 'block' : 'none';
  $('scannerToggle').textContent = scannerOpen ? '▼' : '▶';
}

function setRange(s, e) {
  $('startPort').value = s;
  $('endPort').value = e;
}

// ── localStorage 存储 ──
function saveResults() {
  try {
    var data = {
      openPorts: openPortList,
      probeResults: probeResults,
      host: $('host').value,
      time: new Date().toLocaleString(),
      total: parseInt($('endPort').value) - parseInt($('startPort').value) + 1
    };
    localStorage.setItem('portScannerResults', JSON.stringify(data));
  } catch(e) {}
}

function loadSavedResults() {
  try {
    var raw = localStorage.getItem('portScannerResults');
    if (!raw) return;
    var data = JSON.parse(raw);
    if (!data.openPorts || !data.openPorts.length) return;
    openPortList = data.openPorts;
    probeResults = data.probeResults || {};
    if (data.host) $('host').value = data.host;
    $('resultCard').style.display = 'block';
    $('savedInfo').style.display = 'block';
    $('savedInfo').textContent = '📦 上次扫描: ' + (data.time || '?') + '，共 ' + openPortList.length + ' 个开放端口';
    showResults(openPortList);
  } catch(e) {}
}

// ── 增量扫描 ──
async function deltaScan() {
  var host = $('host').value.trim() || '127.0.0.1';
  var sp = parseInt($('startPort').value) || 200, ep = parseInt($('endPort').value) || 65535;
  var to = parseFloat($('timeout').value) || 0.3, wk = parseInt($('workers').value) || 500;

  setBtnScan(false); $('btnDelta').disabled = true;
  $('resultCard').style.display = 'none'; $('analysisCard').style.display = 'none';
  $('progressCard').style.display = 'block'; $('savedInfo').style.display = 'none';

  // 阶段 1: 快速重检上次开放的端口
  var knownPorts = openPortList.slice();
  $('progressLabel').textContent = '阶段1/2: 重检 ' + knownPorts.length + ' 个已知端口...';
  $('progressCount').textContent = '0 / ' + knownPorts.length;
  $('progressFill').style.width = '0%';
  scanStartTime = Date.now();
  var stillOpen = [];

  if (knownPorts.length > 0) {
    for (var i = 0; i < knownPorts.length; i++) {
      try {
        var r = await fetch('/api/scan/start', {
          method:'POST', headers:{'Content-Type':'application/json'},
          body: JSON.stringify({host:host, start_port:knownPorts[i], end_port:knownPorts[i], timeout:0.5, max_workers:50})
        });
        var d = await r.json();
        if (!d.error) {
          // wait for single-port scan
          await new Promise(function(resolve) {
            var t = setInterval(async function() {
              try {
                var s = await fetch('/api/scan/' + d.scan_id + '/status'), st = await s.json();
                if (st.status === 'completed') {
                  clearInterval(t);
                  if (st.open_ports && st.open_ports.length > 0) stillOpen.push(st.open_ports[0]);
                  resolve();
                }
              } catch(e) {}
            }, 200);
          });
        }
      } catch(e) {}
      $('progressFill').style.width = Math.round((i+1)/knownPorts.length*50) + '%';
      $('progressCount').textContent = (i+1) + ' / ' + knownPorts.length;
    }
  }

  // 阶段 2: 完整范围快速扫描新端口
  $('progressLabel').textContent = '阶段2/2: 扫描新端口 ' + sp + '-' + ep + '...';
  $('progressCount').textContent = '0 / ' + (ep-sp+1);

  try {
    var r = await fetch('/api/scan/start', {
      method:'POST', headers:{'Content-Type':'application/json'},
      body: JSON.stringify({host:host, start_port:sp, end_port:ep, timeout:to, max_workers:wk})
    });
    var d = await r.json();
    if (d.error) { alert(d.error); setBtnScan(true); $('btnDelta').disabled = false; return; }

    await new Promise(function(resolve) {
      var t = setInterval(async function() {
        try {
          var s = await fetch('/api/scan/' + d.scan_id + '/status'), st = await s.json();
          if (st.status === 'completed') {
            clearInterval(t);
            // 合并结果: stillOpen + 新发现的(去重)
            var newPorts = st.open_ports || [];
            var merged = stillOpen.slice();
            newPorts.forEach(function(p) { if (merged.indexOf(p) === -1) merged.push(p); });
            merged.sort(function(a,b) { return a-b; });

            openPortList = merged;
            showResults(merged);
            $('progressFill').style.width = '100%';
            $('progressLabel').textContent = '增量扫描完成';
            $('progressCount').textContent = merged.length + ' 开放 | 新增 ' + (merged.length - stillOpen.length);
            saveResults();
            setBtnScan(true); $('btnDelta').disabled = false;
            resolve();
          }
          // 阶段2进度（50-100%）
          var pct = 50 + Math.round((st.progress||0) / (st.total||1) * 50);
          $('progressFill').style.width = Math.min(pct, 100) + '%';
          $('progressCount').textContent = (st.progress||0) + ' / ' + (st.total||1);
        } catch(e) {}
      }, 300);
    });
  } catch(e) { alert('增量扫描失败: ' + e.message); setBtnScan(true); $('btnDelta').disabled = false; }
}

document.addEventListener('click', function(e) {
  var tab = e.target.closest('.stab');
  if (tab && tab.closest('#searchTabs')) {
    document.querySelectorAll('#searchTabs .stab').forEach(function(t) { t.classList.remove('active'); });
    tab.classList.add('active');
  }
});

document.addEventListener('dblclick', function(e) {
  var tab = e.target.closest('.stab');
  if (tab && tab.closest('#searchTabs')) {
    try { localStorage.setItem('defaultSearchEngine', tab.dataset.url); } catch(err) {}
    var toast = $('searchEngineToast');
    if (toast) {
      toast.textContent = '✅ 已设为默认搜索引擎: ' + (tab.textContent || '').trim();
      toast.style.display = 'block';
      setTimeout(function(){ toast.style.display = 'none'; }, 2000);
    } else {
      alert('已设为默认搜索引擎: ' + (tab.textContent || '').trim());
    }
  }
});

function doSearch() {
  var q = $('searchQ').value.trim();
  if (!q) return;
  var active = document.querySelector('#searchTabs .stab.active');
  var baseUrl = active ? active.dataset.url : 'https://www.google.com/search?q=';
  window.open(baseUrl + encodeURIComponent(q), '_blank');
}

async function checkModel() {
  try {
    var r = await fetch('/api/model/check'), d = await r.json(), el = $('modelStatus');
    if (d.status === 'ok') {
      el.className = 'model-status model-online'; el.innerHTML = '🟢 ' + d.count + '模型';
    } else {
      el.className = 'model-status model-offline'; el.innerHTML = '🔴 离线';
      var env = $('envWarning');
      if (env) env.style.display = 'block';
    }
  } catch {
    $('modelStatus').className = 'model-status model-offline'; $('modelStatus').innerHTML = '🔴 离线';
    var env = $('envWarning');
    if (env) env.style.display = 'block';
  }
}
checkModel();
loadSavedResults();
loadSearchEngines();
loadQuickLinks();
fetch('/api/config/public').then(function(r){ return r.json(); }).then(function(d){
  if (d.site_name) {
    var el = $('siteName');
    if (el) el.textContent = d.site_name;
  }
}).catch(function(){});

async function startScan() {
  var host = $('host').value.trim() || '127.0.0.1';
  var sp = parseInt($('startPort').value) || 200, ep = parseInt($('endPort').value) || 10000;
  var to = parseFloat($('timeout').value) || 0.5, wk = parseInt($('workers').value) || 200;
  if (sp > ep) { alert('起始端口不能大于结束端口'); return; }
  setBtnScan(false); openPortList = []; probeResults = {};
  $('resultCard').style.display = 'none'; $('analysisCard').style.display = 'none';
  $('progressCard').style.display = 'block'; $('progressFill').style.width = '0%';
  $('progressLabel').textContent = '启动扫描...'; $('progressCount').textContent = '0 / ' + (ep-sp+1);
  scanStartTime = Date.now();
  try {
    var r = await fetch('/api/scan/start', { method:'POST', headers:{'Content-Type':'application/json'},
      body: JSON.stringify({host:host, start_port:sp, end_port:ep, timeout:to, max_workers:wk}) });
    var d = await r.json();
    if (d.error) { alert(d.error); setBtnScan(true); return; }
    scanId = d.scan_id; pollScan(scanId, ep-sp+1);
  } catch (e) { alert('失败: ' + e.message); setBtnScan(true); }
}

function pollScan(id, total) {
  if (scanPollTimer) clearInterval(scanPollTimer);
  scanPollTimer = setInterval(async function() {
    try {
      var r = await fetch('/api/scan/' + id + '/status'), d = await r.json();
      if (d.error) { clearInterval(scanPollTimer); setBtnScan(true); return; }
      var pct = total > 0 ? Math.min(100, Math.round(d.progress / total * 100)) : 0;
      $('progressFill').style.width = pct + '%';
      $('progressLabel').textContent = d.status === 'completed' ? '扫描完成' : '扫描中...';
      $('progressCount').textContent = d.progress + ' / ' + d.total;
      if (d.status === 'completed') {
        clearInterval(scanPollTimer); scanPollTimer = null;
        openPortList = d.open_ports || [];
        $('scanTimeInfo').textContent = '耗时 ' + ((Date.now()-scanStartTime)/1000).toFixed(1) + 's';
        showResults(d.open_ports || []); setBtnScan(true);
        saveResults();
      }
    } catch(e) {}
  }, 300);
}

function stopScan() {
  if (scanPollTimer) { clearInterval(scanPollTimer); scanPollTimer = null; }
  setBtnScan(true); $('progressCard').style.display = 'none'; $('progressLabel').textContent = '已停止';
}

function showResults(ports) {
  $('resultCard').style.display = 'block';
  var total = parseInt($('endPort').value) - parseInt($('startPort').value) + 1;
  $('resultSummary').innerHTML =
    '<div class="stat open"><div class="stat-value">' + ports.length + '</div><div class="stat-label">开放</div></div>' +
    '<div class="stat closed"><div class="stat-value">' + (total-ports.length) + '</div><div class="stat-label">关闭</div></div>' +
    '<div class="stat total"><div class="stat-value">' + total + '</div><div class="stat-label">总计</div></div>';
  if (sortMode) _applySort();
  renderGrid();
}

function renderGrid() {
  var filter = $('filterSelect').value, host = $('host').value.trim() || '127.0.0.1', data = [];
  if (filter === 'all' || filter === 'open')
    data = openPortList.map(function(p) { return {port:p, open:true, service:guessService(p), web:probeResults[p]||null}; });
  else if (filter === 'web')
    data = openPortList.filter(function(p) { return probeResults[p] && probeResults[p].is_web; })
      .map(function(p) { return {port:p, open:true, service:guessService(p), web:probeResults[p]}; });
  var grid = $('resultGrid');
  if (data.length === 0) { grid.innerHTML = '<div class="port-grid-empty">暂无匹配的端口</div>'; return; }
  grid.innerHTML = data.map(function(d) {
    var w = d.web, isWeb = w && w.is_web, linkUrl = isWeb ? ((w.scheme || 'http') + '://' + host + ':' + d.port + '/') : null, dh = '', tagClass = 'tag-open', tagText = '● 开放', tagStyle = '';
    if (w) {
      if (w.protocol) {
        var protoColors = {SSH:'#eab308',RDP:'#f97316',VNC:'#a855f7',PostgreSQL:'#3b82f6',MySQL:'#3b82f6',
          Redis:'#ef4444',MSSQL:'#6366f1',MongoDB:'#22c55e',Elasticsearch:'#fbbf24'};
        tagStyle = 'style="background:' + (protoColors[w.protocol] || 'var(--accent)') + '22;color:' + (protoColors[w.protocol] || 'var(--accent)') + '"';
        tagClass = ''; tagText = '● ' + escapeHtml(w.protocol);
      } else if (isWeb) {
        tagClass = 'tag-web'; tagText = '● Web';
      } else if (w.banner) {
        tagClass = 'tag-banner'; tagText = '● 服务';
      }
      if (isWeb) {
        var p = [];
        if (w.title) p.push('<div class="card-web-title">📄 ' + escapeHtml(w.title) + '</div>');
        p.push('<span class="card-web-status">HTTP ' + w.status_code + '</span>');
        if (w.server) p.push(' <span style="color:var(--text-dim);font-size:0.7rem">' + escapeHtml(w.server) + '</span>');
        if (w.content_type) p.push('<br><span class="label">类型:</span> ' + escapeHtml(w.content_type.split(';')[0]));
        dh = p.join('');
      } else {
        var p = [];
        if (w.banner) p.push('<div class="card-banner">📡 ' + escapeHtml(w.banner) + '</div>');
        if (w.error) p.push('<div class="card-error">⚠️ ' + escapeHtml(w.error) + '</div>');
        if (!w.banner && !w.error) p.push('<span style="color:var(--text-dim)">非 HTTP 服务</span>');
        dh = p.join('');
      }
    } else { dh = '<span style="color:var(--text-dim)">点击「探测 Web」</span>'; }
    var pc2 = isWeb
      ? '<a href="' + linkUrl + '" target="_blank" class="port-num-link">' + d.port + ' ↗</a>'
      : '<span class="port-num">' + d.port + '</span>';
    return '<div class="port-card" draggable="true" data-port="' + d.port + '"><div class="card-header">' + pc2 + '<span class="port-tag ' + tagClass + '" ' + tagStyle + '>' + tagText + '</span></div>' +
      '<div class="card-service">' + d.service + (isWeb?' · HTTP':'') + '</div><div class="card-detail">' + dh + '</div></div>';
  }).join('');
  setTimeout(function(){ initPortSortable(); }, 0);
}

function renderSearchEngines(engines, firstIdx) {
  var container = $('searchTabs');
  if (!container) return;
  if (!engines || !engines.length) {
    engines = [
      {"name":"Google","url":"https://www.google.com/search?q="},
      {"name":"Bing","url":"https://www.bing.com/search?q="},
      {"name":"百度","url":"https://www.baidu.com/s?wd="},
      {"name":"DuckDuckGo","url":"https://duckduckgo.com/?q="},
    ];
  }
  var saved = null;
  try { saved = localStorage.getItem('defaultSearchEngine'); } catch(err) {}
  var firstActiveIdx = 0;
  if (saved) {
    var found = false;
    for (var i = 0; i < engines.length; i++) {
      if (engines[i].url === saved) { firstActiveIdx = i; found = true; break; }
    }
    if (!found) firstActiveIdx = typeof firstIdx === 'number' ? firstIdx : 0;
  } else {
    firstActiveIdx = typeof firstIdx === 'number' ? firstIdx : 0;
  }
  container.innerHTML = engines.map(function(en, i){
    return '<button class="stab ' + (i === firstActiveIdx ? 'active' : '') + '" data-url="' + escapeHtml(en.url) + '">' + escapeHtml(en.name) + '</button>';
  }).join('');
}

function renderQuickLinks(links) {
  var container = $('quickLinks');
  var sideContainer = $('yamlLinks');
  if ((!links || !links.length)) {
    links = [
      {"name":"DeepSeek","url":"https://chat.deepseek.com","emoji":"🤖"},
      {"name":"Z.AI","url":"https://z.ai","emoji":"🧠"},
      {"name":"ChatGPT","url":"https://chatgpt.com","emoji":"💬"},
      {"name":"Nodeloc","url":"https://nodeloc.com","emoji":"🌐"},
    ];
  }
  var html = links.map(function(lk){
    var label = (lk.emoji ? lk.emoji + ' ' : '') + escapeHtml(lk.name);
    return '<a class="ql-item" href="' + escapeHtml(lk.url) + '" target="_blank">' + label + '</a>';
  }).join('');
  if (container) container.innerHTML = html;
  if (sideContainer) {
    sideContainer.innerHTML = links.map(function(lk, i){
      var label = (lk.emoji ? lk.emoji + ' ' : '') + escapeHtml(lk.name);
      return '<a class="side-result-item" href="' + escapeHtml(lk.url) + '" target="_blank">' +
        '<span class="sr-port">#' + (i+1) + '</span>' +
        '<span class="sr-name" title="' + escapeHtml(lk.name) + '">' + label + '</span>' +
        '<span class="sr-link">↗</span></a>';
    }).join('');
  }
}

function loadSearchEngines() {
  fetch('/api/search-engines').then(function(r){ return r.json(); }).then(function(d){
    var list = (d && d.engines) ? d.engines : [];
    if (!list.length) return;
    var current = document.querySelector('#searchTabs .stab.active');
    var idx = current ? Array.from(document.querySelectorAll('#searchTabs .stab')).indexOf(current) : 0;
    renderSearchEngines(list, Math.max(0, idx));
  }).catch(function(){});
}

function loadQuickLinks() {
  fetch('/api/quick-links').then(function(r){ return r.json(); }).then(function(d){
    var list = (d && d.links) ? d.links : [];
    if (!list.length) return;
    renderQuickLinks(list);
  }).catch(function(){});
}

function setupPortCardDragDrop() {
  var grid = $('resultGrid');
  if (!grid) return;
  var dragEl = null, placeholder = null;
  document.removeEventListener('mousemove', _onDragMove);
  document.removeEventListener('mouseup', _onDragEnd);
  function _onDragMove(e) {
    if (!dragEl) return;
    e.preventDefault();
    var x = e.clientX, y = e.clientY;
    if (placeholder) {
      placeholder.style.left = (x - 8) + 'px';
      placeholder.style.top = (y - 8) + 'px';
    }
    var children = Array.from(grid.querySelectorAll('.port-card'));
    var dragRect = dragEl.getBoundingClientRect();
    var dragMid = dragRect.top + dragRect.height / 2;
    var moved = false;
    for (var i = 0; i < children.length; i++) {
      var card = children[i];
      if (card === dragEl) continue;
      var rect = card.getBoundingClientRect();
      var mid = rect.top + rect.height / 2;
      if (y < mid && dragMid > mid) {
        grid.insertBefore(dragEl, card);
        moved = true;
        break;
      } else if (y >= mid && dragMid < mid) {
        var next = card.nextSibling;
        if (next) grid.insertBefore(dragEl, next);
        else grid.appendChild(dragEl);
        moved = true;
        break;
      }
    }
    if (!moved) {
      var last = children[children.length - 1];
      if (last && last !== dragEl && y >= last.getBoundingClientRect().top + last.getBoundingClientRect().height / 2) {
        grid.appendChild(dragEl);
      }
    }
  }
  function _onDragEnd() {
    if (!dragEl) return;
    document.removeEventListener('mousemove', _onDragMove);
    document.removeEventListener('mouseup', _onDragEnd);
    if (placeholder && placeholder.parentNode) placeholder.parentNode.removeChild(placeholder);
    var port = parseInt(dragEl.getAttribute('data-port'), 10);
    var cards = Array.from(grid.querySelectorAll('.port-card'));
    var newIdx = cards.indexOf(dragEl);
    var oldIdx = openPortList.indexOf(port);
    if (oldIdx !== -1 && newIdx !== -1 && oldIdx !== newIdx) {
      openPortList.splice(oldIdx, 1);
      var insertAt = newIdx;
      if (insertAt > openPortList.length) insertAt = openPortList.length;
      openPortList.splice(insertAt, 0, port);
      saveResults();
    }
    dragEl.classList.remove('dragging');
    dragEl = null;
    renderGrid();
  }
  function _onCardMouseDown(e) {
    var card = e.target.closest ? e.target.closest('.port-card') : null;
    if (!card) return;
    if (e.target.closest('a')) return;
    e.preventDefault();
    dragEl = card;
    card.classList.add('dragging');
    placeholder = document.createElement('div');
    placeholder.style.cssText = 'position:fixed;width:8px;height:8px;background:var(--accent);border-radius:50%;pointer-events:none;z-index:99999;opacity:0.8;';
    placeholder.style.left = (e.clientX - 4) + 'px';
    placeholder.style.top = (e.clientY - 4) + 'px';
    document.body.appendChild(placeholder);
    document.addEventListener('mousemove', _onDragMove, {passive: false});
    document.addEventListener('mouseup', _onDragEnd);
  }
  grid.removeEventListener('mousedown', _onCardMouseDown);
  grid.addEventListener('mousedown', _onCardMouseDown);
}

function guessService(port) {
  var m = {21:'FTP',22:'SSH',23:'Telnet',25:'SMTP',53:'DNS',80:'HTTP',110:'POP3',143:'IMAP',443:'HTTPS',445:'SMB',
    993:'IMAPS',995:'POP3S',1433:'MSSQL',1521:'Oracle',2049:'NFS',3306:'MySQL',3389:'RDP',5432:'PostgreSQL',
    6379:'Redis',8080:'HTTP-Alt',8443:'HTTPS-Alt',27017:'MongoDB',5000:'Dev Server',3000:'Node/Grafana',
    9090:'Prometheus',5601:'Kibana',9200:'Elasticsearch',211:'Koodo Reader',214:'OList',217:'Jellyfin',
    218:'FreeLLMAPI',219:'Hermes Agent',222:'SRS',230:'SpeedTest'};
  return m[port] || '未知';
}
function escapeHtml(s) { return s ? String(s).replace(/[&<>"]/g,function(m){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]||m;}) : ''; }

// ── 排序 ──
var sortMode = null; // { by: 'port'|'name', dir: 'asc'|'desc' } or null = user custom

function _portCategory(port, probe) {
  if (probe && probe.is_web) return 0;
  if (probe && probe.protocol) return 1;
  var known = guessService(port);
  if (known && known !== '未知') return 2;
  return 3;
}

function _portSortName(port) {
  var probe = probeResults[port] || {};
  if (probe && probe.protocol) return probe.protocol;
  if (probe && probe.is_web) {
    return probe.title || guessService(port);
  }
  return guessService(port);
}

function sortPorts(by, dir) {
  sortMode = { by: by, dir: dir };
  _applySort();
  _updateSortButtons();
  renderGrid();
}

function _applySort() {
  if (!sortMode || !openPortList.length) return;
  var by = sortMode.by, dir = sortMode.dir;
  var mul = dir === 'asc' ? 1 : -1;
  openPortList.sort(function(a, b) {
    var catA = _portCategory(a, probeResults[a]);
    var catB = _portCategory(b, probeResults[b]);
    if (catA !== catB) return catA - catB;
    if (by === 'port') {
      return (a - b) * mul;
    } else {
      var nameA = _portSortName(a).toLowerCase();
      var nameB = _portSortName(b).toLowerCase();
      if (nameA < nameB) return -1 * mul;
      if (nameA > nameB) return 1 * mul;
      return a - b;
    }
  });
}

function _updateSortButtons() {
  ['sortPortAsc','sortPortDesc','sortNameAsc','sortNameDesc'].forEach(function(id) {
    var el = $(id);
    if (el) el.classList.remove('active');
  });
  if (!sortMode) return;
  var id = 'sort' + (sortMode.by === 'port' ? 'Port' : 'Name') + (sortMode.dir === 'asc' ? 'Asc' : 'Desc');
  var el = $(id);
  if (el) el.classList.add('active');
}

function clearSort() {
  sortMode = null;
  _updateSortButtons();
}

function probeAllWeb() {
   var host = $('host').value.trim() || '127.0.0.1';
   if (!openPortList.length) return;
   $('btnProbe').disabled = true; $('probeStatus').textContent = '探测 ' + openPortList.length + ' 个端口...';
   probeResults = {};
   fetch('/api/probe/stream', { method:'POST', headers:{'Content-Type':'application/json'},
     body: JSON.stringify({host:host, ports:openPortList, timeout:3}) })
   .then(function(r) { return r.body.getReader(); })
   .then(function(reader) {
     var decoder = new TextDecoder();
     var buffer = '';
     function read() {
       reader.read().then(function({value, done}) {
          if (done) {
            $('probeStatus').textContent = '✅ 已探测 ' + Object.keys(probeResults).length + ' 个端口';
            if (sortMode) { _applySort(); renderGrid(); }
            $('btnProbe').disabled = false; return;
          }
         buffer += decoder.decode(value, {stream:true});
         var lines = buffer.split('\n');
         buffer = lines.pop();
         lines.forEach(function(line) {
           if (line.startsWith('data: ')) {
             var data = JSON.parse(line.slice(6));
             for (var port in data) {
               probeResults[port] = data[port];
             }
             renderGrid(); saveResults();
           }
         });
         read();
       });
     }
     read();
   }).catch(function(e) { $('probeStatus').textContent = '❌ 失败'; $('btnProbe').disabled = false; });
 }

async function analyzeWithAI() {
  if (!Object.keys(probeResults).length) { alert('请先探测 Web 服务'); return; }
  var host = $('host').value.trim() || '127.0.0.1';
  $('analysisCard').style.display = 'block';
  $('analysisLoading').classList.remove('hidden'); $('analysisError').classList.add('hidden');
  $('analysisContent').classList.add('hidden'); $('btnAnalyze').disabled = true;
  try {
    var r = await fetch('/api/analyze', { method:'POST', headers:{'Content-Type':'application/json'},
      body: JSON.stringify({host:host, probe_results:probeResults}) });
    var d = await r.json(); $('analysisLoading').classList.add('hidden');
    if (d.error) { $('analysisError').classList.remove('hidden'); $('analysisErrorText').textContent = '❌ ' + d.error; }
    else { $('analysisContent').classList.remove('hidden'); $('analysisContent').innerHTML = renderMarkdown(d.analysis || ''); }
  } catch(e) { $('analysisLoading').classList.add('hidden'); $('analysisError').classList.remove('hidden');
    $('analysisErrorText').textContent = '❌ 请求失败'; }
  $('btnAnalyze').disabled = false;
}

function renderMarkdown(text) {
  if (typeof marked !== 'undefined' && marked.parse) {
    return marked.parse(text || '');
  }
  var h = escapeHtml(text || '');
  h = h.replace(/```(\w*)\n([\s\S]*?)```/g, '<pre style="background:#1a2332;border:1px solid var(--border);border-radius:6px;padding:12px;overflow-x:auto;font-size:0.8rem"><code>$2</code></pre>');
  h = h.replace(/`([^`]+)`/g, '<code style="background:#1a2332;padding:1px 5px;border-radius:3px;font-size:0.85em">$1</code>');
  h = h.replace(/^### (.+)$/gm, '<h3>$1</h3>'); h = h.replace(/^## (.+)$/gm, '<h2>$1</h2>');
  h = h.replace(/^# (.+)$/gm, '<h1>$1</h1>'); h = h.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
  h = h.replace(/^- (.+)$/gm, '<li>$1</li>');
  h = h.replace(/(<li>.*<\/li>\n?)+/g, '<ul style="padding-left:20px;margin:6px 0">$&</ul>');
  h = h.replace(/^\d+\. (.+)$/gm, '<li>$1</li>');
  h = h.replace(/\n\n/g, '</p><p style="margin:8px 0">');
  h = '<p style="margin:8px 0">' + h + '</p>'; return h;
}

// ── 侧边悬浮搜索窗 ──
function toggleSidePanel() {
  var p = $('sidePanel'), t = $('sideToggle');
  if (p.classList.contains('hidden')) {
    p.classList.remove('hidden'); t.style.display = 'none';
    filterPorts();
  } else {
    p.classList.add('hidden'); t.style.display = 'flex';
  }
}

function filterPorts() {
  var q = ($('sideSearch').value || '').toLowerCase().trim();
  var list = $('sideResults'), host = $('host').value.trim() || '127.0.0.1';

  if (!openPortList || !openPortList.length) {
    list.innerHTML = '<div class="side-empty">暂无扫描数据<br><span style="font-size:0.7rem">请先进行端口扫描</span></div>';
    return;
  }

  var matched = [];
  if (!q) {
    // 无搜索词：显示前 50 个
    matched = openPortList.slice(0, 50);
  } else {
    matched = openPortList.filter(function(p) {
      var svc = guessService(p).toLowerCase();
      var web = probeResults[p] || {};
      var title = (web.title || '').toLowerCase();
      var server = (web.server || '').toLowerCase();
      var pt = String(p);
      return pt.indexOf(q) !== -1 || svc.indexOf(q) !== -1 || title.indexOf(q) !== -1 || server.indexOf(q) !== -1;
    });
  }

  if (!matched.length) {
    list.innerHTML = '<div class="side-empty">🔍 未匹配到端口</div>';
    return;
  }

  list.innerHTML = matched.map(function(p) {
    var w = probeResults[p];
    var isWeb = w && w.is_web;
    var name = guessService(p);
    var title = w && w.title ? w.title : '';
    var badge = isWeb ? '<span class="sr-badge">Web</span>' : '';
    var link = isWeb ? '<a href="http://' + host + ':' + p + '/" target="_blank" class="sr-link">↗</a>' : '';
    var display = name;
    if (title) display += ' · ' + (title.length > 30 ? title.slice(0,30)+'…' : title);
    if (!isWeb && !title && w && w.banner) display += ' · ' + w.banner.slice(0,25);
    return '<div class="side-result-item">' +
      '<span class="sr-port">' + p + '</span>' +
      badge + ' ' + link + ' ' +
      '<span class="sr-name" title="' + escapeHtml(display) + '">' + escapeHtml(display) + '</span>' +
      '</div>';
  }).join('');
  if (!q && openPortList.length > 50) {
    list.innerHTML += '<div class="side-empty" style="padding:8px;font-size:0.72rem">仅显示前 50 个，输入关键词精确搜索</div>';
  }
}

async function sideRagSearch() {
  var query = $('sideRag'), answer = $('sideRagAnswer'), btn = $('btnSideRag');
  var q = query.value.trim();
  if (!q) return;

  // 用已探测结果作为上下文
  var context = '以下是本地主机 ' + ($('host').value || '127.0.0.1') + ' 的端口扫描结果：\n\n';
  openPortList.forEach(function(p) {
    var w = probeResults[p];
    var line = '端口 ' + p + ' (' + guessService(p) + ')';
    if (w) {
      if (w.is_web) line += ' — HTTP ' + w.status_code + '，标题: ' + (w.title || '无');
      if (w.server) line += '，Server: ' + w.server;
      if (w.banner) line += '，Banner: ' + w.banner;
    }
    context += '- ' + line + '\n';
  });

  answer.style.display = 'block';
  answer.innerHTML = '检索中<span class="loading-dots"></span>';
  btn.disabled = true;
  try {
    var r = await fetch('/api/rag', { method:'POST', headers:{'Content-Type':'application/json'},
      body: JSON.stringify({context: context, query: q}) });
    var d = await r.json();
    if (d.error) { answer.innerHTML = '❌ ' + escapeHtml(d.error); }
    else { answer.innerHTML = renderMarkdown(d.answer); }
  } catch(e) { answer.innerHTML = '❌ 请求失败'; }
  btn.disabled = false;
}

function initPortSortable() {
  var grid = $('resultGrid');
  if (!grid || typeof Sortable === 'undefined') return;
  if (grid._sortableInstance) { grid._sortableInstance.destroy(); grid._sortableInstance = null; }
  grid._sortableInstance = Sortable.create(grid, {
    animation: 'auto',
    handle: '.port-card',
    onEnd: function() {
      var cards = Array.from(grid.querySelectorAll('.port-card'));
      var newOrder = cards.map(function(c) { return parseInt(c.getAttribute('data-port'), 10); });
      var oldSet = {};
      openPortList.forEach(function(p, i) { oldSet[p] = true; });
      var newList = [];
      newOrder.forEach(function(p) { if (oldSet[p]) newList.push(p); });
      var setNow = {};
      newList.forEach(function(p) { setNow[p] = true; });
      openPortList.forEach(function(p) { if (!setNow[p]) newList.push(p); });
      var moved = newList.length && (newList.join(',') !== openPortList.join(','));
      openPortList = newList;
      if (moved) {
        sortMode = null;
        _updateSortButtons();
      }
      saveResults();
      if (moved) renderGrid();
      if (!$('sidePanel').classList.contains('hidden')) filterPorts();
    }
  });
}

// 每次探测后更新侧边结果
var _origRenderGrid = renderGrid;
renderGrid = function() {
  _origRenderGrid();
  if (!$('sidePanel').classList.contains('hidden')) filterPorts();
};

// ── 左侧 AI 对话 ──
function toggleChat() {
  var p = $('chatPanel'), t = $('chatToggle');
  if (p.classList.contains('hidden')) {
    p.classList.remove('hidden'); t.style.display = 'none';
  } else {
    p.classList.add('hidden'); t.style.display = 'flex';
  }
}

async function doChat() {
  var input = $('chatInput'), body = $('chatBody'), btn = $('btnChat');
  var q = input.value.trim();
  if (!q) return;
  input.value = '';
  body.innerHTML += '<div class="chat-msg chat-user">' + escapeHtml(q) + '</div>';
  body.innerHTML += '<div class="chat-msg chat-ai loading">思考中<span class="loading-dots"></span></div>';
  body.scrollTop = body.scrollHeight;
  btn.disabled = true;
  try {
    var r = await fetch('/api/chat', { method:'POST', headers:{'Content-Type':'application/json'},
      body: JSON.stringify({query: q}) });
    var d = await r.json();
    body.querySelector('.chat-msg.loading').remove();
    if (d.error) {
      body.innerHTML += '<div class="chat-msg chat-err">❌ ' + escapeHtml(d.error) + '</div>';
    } else {
      body.innerHTML += '<div class="chat-msg chat-ai">' + renderMarkdown(d.answer) + '</div>';
    }
  } catch(e) {
    body.querySelector('.chat-msg.loading').remove();
    body.innerHTML += '<div class="chat-msg chat-err">❌ 请求失败</div>';
  }
  body.scrollTop = body.scrollHeight;
  btn.disabled = false;
}
</script>
<script>
(function(){
  try {
    fetch('/api/public-ip').then(function(r){return r.json()}).then(function(d){
      if (d.ip) {
        var w = $('publicIpWarning');
        if (w) {
          w.style.display = 'block';
          w.innerHTML = '<strong>⚠️ 公开暴露风险：</strong>此服务已绑定公网，当前出口IP: <code>' + d.ip + '</code>。远程协议（SSH/RDP/VNC）探测结果请谨慎处理，避免向公网暴露敏感端口与配置。';
        }
        var tip = $('aiTip');
        if (tip) {
          tip.style.display = 'block';
          tip.innerHTML = '<strong>🔴 当前为公网模式：</strong> 当前出口IP: <code>' + d.ip + '</code>，服务监听 <code>0.0.0.0:5000</code>。请确认：
            1) 仅扫描授权目标；
            2) 已关闭不必要的远程管理端口；
            3) 生产环境请使用Nginx反向代理+HTTPS/鉴权。';
        }
      }
    }).catch(function(){});
  } catch(e) {}
})();
</script>
</script>
<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/sortablejs@1.15.0/Sortable.min.js"></script>
<footer class="footer">
  Powered by <span>AI</span> &amp; <span>leebro</span>
</footer>
</body>
</html>"""
