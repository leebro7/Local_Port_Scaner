# 🔍 Local Port Scanner

> Lightweight local port scanner with multi-threaded scanning, service probing, HTTP detection, and AI-powered security analysis.

[中文版本](README.md)

---

## Features

| Feature | Description |
|---------|-------------|
| 🚀 Multi-threaded Scanning | Default range 200–65535, configurable concurrency (default 500 workers) |
| 🌐 HTTP/HTTPS Probing | Auto-detect web services, extract title, Server header, Content-Type, body preview |
| 🔧 Protocol Identification | SSH, PostgreSQL, MySQL, Redis, RDP, MSSQL, MongoDB, Elasticsearch, VNC |
| 🤖 AI Security Analysis | Send scan results to a local LLM for risk assessment and recommendations |
| 💬 AI Chat & RAG | Built-in chat panel with retrieval-augmented generation over scan results |
| 📊 Real-time Progress | Background scanning with frontend polling, live progress and open ports |
| 🔍 Search Engine Bar | Top search bar with Google / Bing / Baidu / DuckDuckGo switching |
| 📌 Quick Links | Customizable quick links via YAML configuration |
| 💾 Result Persistence | Results auto-saved to localStorage with drag-drop reordering and multi-mode sorting |
| 📡 Public IP Detection | Automatically fetch and display public IP |

## Sorting

After scanning, the results bar provides 4 sort buttons:

| Button | Description |
|--------|-------------|
| `Port↑` | Port number ascending (low → high) |
| `Port↓` | Port number descending (high → low) |
| `Name↑` | Service name A-Z ascending |
| `Name↓` | Service name Z-A descending |

**Group priority** (within each group, sort by the selected method):
1. 🌐 Web services (HTTP/HTTPS)
2. 🔧 Special protocols (SSH, Redis, MySQL, etc.)
3. 📋 Known services (port maps to a known service name)
4. ❓ Other (unidentified ports)

**Interaction with drag-and-drop**:
- Clicking a sort button automatically arranges ports by the selected rule
- After manually dragging to reorder, sort mode is automatically cleared (returns to custom order)
- Click a sort button again to re-apply sorting

---

---

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

Optional dependencies (enhanced functionality):
```bash
pip install python-nmap theport pyyaml
```

### 2. Configure Environment

```bash
cp .env.example .env
# Edit .env with your LLM configuration
```

### 3. Run

```bash
python server.py          # Default port 5000
python server.py 8080     # Custom port
```

Open `http://127.0.0.1:5000` in your browser.

---

## Configuration

Via `.env` file or environment variables:

| Variable | Description | Default |
|----------|-------------|---------|
| `LOCAL_MODEL_URL` | Local LLM API endpoint (OpenAI-compatible) | `http://127.0.0.1:8080/v1` |
| `LOCAL_MODEL_NAME` | Model name | `auto` |
| `LOCAL_API_KEY` | API key | *(empty)* |
| `SCAN_TIMEOUT` | Socket timeout per port (seconds) | `0.3` |
| `MAX_WORKERS` | Concurrent scan threads | `500` |
| `PORT_START` | Default scan start port | `200` |
| `PORT_END` | Default scan end port | `65535` |
| `SITE_NAME` | Site name | `NavHome` |

---

## API Reference

Base path: `/api`

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/` | Web UI |
| `GET` | `/public-ip` | Get public IP |
| `GET` | `/config/public` | Get site config |
| `GET` | `/quick-links` | List quick links |
| `GET` | `/search-engines` | List search engines |
| `POST` | `/scan/start` | Start background scan, returns `scan_id` |
| `GET` | `/scan/<scan_id>/status` | Poll scan progress |
| `POST` | `/probe` | Batch probe ports (JSON response) |
| `POST` | `/probe/stream` | Same as probe, SSE streaming |
| `POST` | `/analyze` | AI security analysis |
| `GET` | `/model/check` | Check LLM connectivity |
| `POST` | `/chat` | AI chat |
| `POST` | `/rag` | Retrieval-augmented Q&A |

### Example: Start a Scan

```bash
curl -X POST http://127.0.0.1:5000/api/scan/start \
  -H "Content-Type: application/json" \
  -d '{"host":"127.0.0.1","start_port":1,"end_port":1024,"timeout":0.3,"max_workers":200}'
```

Response:
```json
{"scan_id":"a1b2c3d4e5f6","total":1024}
```

### Example: Check Progress

```bash
curl http://127.0.0.1:5000/api/scan/a1b2c3d4e5f6/status
```

### Example: Probe Ports

```bash
curl -X POST http://127.0.0.1:5000/api/probe \
  -H "Content-Type: application/json" \
  -d '{"host":"127.0.0.1","ports":[80,443,3000,8080],"timeout":3}'
```

---

## Customization

### Quick Links (`quick_links.yaml`)

```yaml
- name: DeepSeek
  url: https://chat.deepseek.com
  emoji: "🤖"
- name: My Service
  url: http://192.168.1.100:8080
  emoji: "🏠"
```

### Search Engines (`search_engines.yaml`)

```yaml
- name: Google
  url: https://www.google.com/search?q=
- name: Baidu
  url: https://www.baidu.com/s?wd=
```

---

## Architecture

```
server.py                 # Entry point
├── src/web/app.py        # Flask application
├── src/web/template.py   # Frontend SPA (HTML/CSS/JS)
├── src/routes.py         # API routes
├── src/tasks.py          # Background scan tasks
├── src/ports.py          # Port checking + protocol detection
├── src/http_probe/probe.py  # HTTP/HTTPS probing
├── src/ai_client.py      # LLM client
└── src/config.py         # Configuration loader
```

Scan pipeline:
1. **Port Scan** — `ThreadPoolExecutor` concurrent TCP connect checks
2. **Service Probe** — nmap service detection → protocol fingerprinting → HTTP probing → banner grab
3. **AI Analysis** — Send probe results to local LLM for security assessment

---

## Notes

- `.env` file required for first-time setup
- AI features are optional — scanning and probing work without LLM configuration
- For large port ranges, increase `MAX_WORKERS` and `SCAN_TIMEOUT` accordingly
- HTTP probing uses a hard deadline mechanism to prevent hanging on slow services
- For local/internal network use only. Do not use on networks without authorization.

---

## License

MIT © 2026
