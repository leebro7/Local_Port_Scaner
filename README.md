# 🔍 本地端口扫描器

> 轻量级本地端口扫描工具，集成多线程扫描、服务探测、HTTP 网页识别与 AI 安全分析。

[English Version](README-EN.md)

---

## 功能特性

| 特性 | 说明 |
|------|------|
| 🚀 多线程端口扫描 | 默认扫描 200–65535，支持自定义范围和并发数（默认 500 线程） |
| 🌐 HTTP/HTTPS 探测 | 自动识别网页服务，提取标题、Server 头、Content-Type、正文预览 |
| 🔧 协议识别 | 支持 SSH、PostgreSQL、MySQL、Redis、RDP、MSSQL、MongoDB、Elasticsearch、VNC |
| 🤖 AI 安全分析 | 调用本地 LLM 对扫描结果进行风险评估和安全建议 |
| 💬 AI 对话与 RAG | 内置 AI 聊天面板，支持基于扫描结果的检索增强问答 |
| 📊 实时进度 | 后台扫描 + 前端轮询，实时显示进度和开放端口 |
| 🔍 搜索引擎集成 | 顶部搜索栏，支持 Google / Bing / 百度 / DuckDuckGo 快速切换 |
| 📌 快捷链接 | 可自定义常用链接，通过 YAML 配置 |
| 💾 结果持久化 | 扫描结果自动保存到 localStorage，支持拖拽排序和多种排序方式 |
| 📡 公网 IP 检测 | 自动获取并展示公网 IP |

## 排序功能

扫描完成后，结果栏提供 4 种排序按钮：

| 按钮 | 说明 |
|------|------|
| `端口↑` | 端口号正序（小 → 大） |
| `端口↓` | 端口号倒序（大 → 小） |
| `名称↑` | 服务名 A-Z 正序 |
| `名称↓` | 服务名 Z-A 倒序 |

**分组优先级**（组内再按选定方式排序）：
1. 🌐 Web 服务（HTTP/HTTPS）
2. 🔧 特殊协议（SSH、Redis、MySQL 等已识别协议）
3. 📋 已知服务（端口对应已知服务名）
4. ❓ 其他（未识别端口）

**与拖拽排序的交互**：
- 点击排序按钮后，端口按规则自动排列
- 手动拖拽调整顺序后，排序模式自动清除（恢复为自定义顺序）
- 再次点击排序按钮可重新应用排序

---

---

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

可选依赖（增强功能）：
```bash
pip install python-nmap theport pyyaml
```

### 2. 配置环境变量

```bash
cp .env.example .env
# 编辑 .env，填写你的 LLM 配置
```

### 3. 启动服务

```bash
python server.py          # 默认端口 5000
python server.py 8080     # 指定端口
```

浏览器打开 `http://127.0.0.1:5000`。

---

## 配置说明

通过 `.env` 文件或环境变量配置：

| 变量 | 说明 | 默认值 |
|------|------|--------|
| `LOCAL_MODEL_URL` | 本地 LLM API 端点（OpenAI 兼容格式） | `http://127.0.0.1:8080/v1` |
| `LOCAL_MODEL_NAME` | 模型名称 | `auto` |
| `LOCAL_API_KEY` | API 密钥 | *(空)* |
| `SCAN_TIMEOUT` | 端口扫描 socket 超时（秒） | `0.3` |
| `MAX_WORKERS` | 扫描并发线程数 | `500` |
| `PORT_START` | 默认扫描起始端口 | `200` |
| `PORT_END` | 默认扫描结束端口 | `65535` |
| `SITE_NAME` | 站点名称 | `NavHome` |

---

## API 接口

基础路径：`/api`

| 方法 | 路径 | 说明 |
|------|------|------|
| `GET` | `/` | Web UI 首页 |
| `GET` | `/public-ip` | 获取公网 IP |
| `GET` | `/config/public` | 获取站点配置 |
| `GET` | `/quick-links` | 获取快捷链接列表 |
| `GET` | `/search-engines` | 获取搜索引擎列表 |
| `POST` | `/scan/start` | 启动后台扫描，返回 `scan_id` |
| `GET` | `/scan/<scan_id>/status` | 查询扫描进度和结果 |
| `POST` | `/probe` | 批量探测端口服务信息（JSON 响应） |
| `POST` | `/probe/stream` | 同上，SSE 流式响应 |
| `POST` | `/analyze` | AI 安全分析 |
| `GET` | `/model/check` | 检查 LLM 连接状态 |
| `POST` | `/chat` | AI 对话 |
| `POST` | `/rag` | 检索增强问答 |

### 示例：启动扫描

```bash
curl -X POST http://127.0.0.1:5000/api/scan/start \
  -H "Content-Type: application/json" \
  -d '{"host":"127.0.0.1","start_port":1,"end_port":1024,"timeout":0.3,"max_workers":200}'
```

返回：
```json
{"scan_id":"a1b2c3d4e5f6","total":1024}
```

### 示例：查询进度

```bash
curl http://127.0.0.1:5000/api/scan/a1b2c3d4e5f6/status
```

### 示例：探测端口

```bash
curl -X POST http://127.0.0.1:5000/api/probe \
  -H "Content-Type: application/json" \
  -d '{"host":"127.0.0.1","ports":[80,443,3000,8080],"timeout":3}'
```

---

## 自定义配置

### 快捷链接 (`quick_links.yaml`)

```yaml
- name: DeepSeek
  url: https://chat.deepseek.com
  emoji: "🤖"
- name: My Service
  url: http://192.168.1.100:8080
  emoji: "🏠"
```

### 搜索引擎 (`search_engines.yaml`)

```yaml
- name: Google
  url: https://www.google.com/search?q=
- name: 百度
  url: https://www.baidu.com/s?wd=
```

---

## 架构概览

```
server.py                 # 入口
├── src/web/app.py        # Flask 应用
├── src/web/template.py   # 前端 SPA（HTML/CSS/JS）
├── src/routes.py         # API 路由
├── src/tasks.py          # 后台扫描任务
├── src/ports.py          # 端口检测 + 协议识别
├── src/http_probe/probe.py  # HTTP/HTTPS 探测
├── src/ai_client.py      # LLM 客户端
└── src/config.py         # 配置加载
```

扫描流程：
1. **端口扫描** — `ThreadPoolExecutor` 并发 TCP connect 检测
2. **服务探测** — nmap 服务识别 → 协议特征探测 → HTTP 探测 → Banner 抓取
3. **AI 分析** — 将探测结果发送给本地 LLM 进行安全评估

---

## 注意事项

- 首次使用需配置 `.env` 文件
- AI 功能为可选，不配置 LLM 也可以使用扫描和探测功能
- 扫描大量端口时建议适当调高 `MAX_WORKERS` 和 `SCAN_TIMEOUT`
- HTTP 探测使用硬超时机制，防止慢速服务导致请求挂起
- 仅供本地/内网使用，请勿用于未经授权的网络

---

## License

MIT © 2026
