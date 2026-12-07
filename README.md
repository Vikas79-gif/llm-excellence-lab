<div align="center">

# 🧪 LLM Excellence Lab

A fully organized, runnable collection of **238 LLM apps & agents** across **15 categories** — plus an
automated demo suite, a pinned MCP environment, and a Gemini-compatible LLM layer that carries a fresh
machine from clone to running agents end-to-end.

> Apache-2.0 · built on the original awesome-llm-apps collection

<br>

[![Apps](https://img.shields.io/badge/Apps-238-7c3aed)](README.md#full-app-catalog)
[![Categories](https://img.shields.io/badge/Categories-15-2ea44f)]
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776ab)]
[![Node](https://img.shields.io/badge/Node-18%2B-3c873a)]
[![MCP suite](https://img.shields.io/badge/MCP%20suite-8%20apps-blueviolet)]
[![Demos](https://img.shields.io/badge/Demos-7%2F7%20passing-4caf50)]
[![CI](https://img.shields.io/badge/CI-3%20jobs-informational)]
[![License](https://img.shields.io/badge/License-Apache--2.0-9e29b6)]

<br>

**SETUP** → **ORGANIZE** → **ENVIRONMENT** → **KEYS (.env)** → **RUN DEMOS** → **TEST** → **LAUNCH MCP SUITE** → **VERIFY** → **PUSH**

</div>

<div align="center">

|  |  |  |  |
|:---:|:---:|:---:|:---:|
| **2,050** tracked files | **238** apps | **15** categories | **41** passing tests |
| **7** demo modules | **8** MCP apps | **3** CI jobs | **10** showcase images |

</div>

### 📑 Table of Contents

| **Getting started** | **Reference** |
|:--------------------|:--------------|
| [① Quick Start — 60 seconds](#quick-start) | [⑥ Repository Layout](#layout) |
| [② Environment Variables](#env-variables) | [⑦ Showcase](#showcase) |
| [③ Troubleshooting & FAQ](#troubleshooting) | [⑧ Setup](#setup) |
| [④ Future Scope](#future-scope) | [⑨ Run](#run) |
| [⑤ Workflow Diagram](#workflow) | [⑩ Deployment](#deployment) |
| [⑪ Protocol Summary](#protocol) | [⑫ CI / Reproduction](#ci-reproduction) |
| **[📄 Presentation PDF — full procedure, architecture & internals](docs/presentation/LLM_LAB_PRESENTATION.pdf)** | |
| **[🔗 Full App Catalog — all 238 apps](#full-app-catalog)** | |

---

<a id="quick-start"></a>
## 01 · 🧭 Quick Start (60 seconds)

The fastest path from zero to a working agent:

```powershell
# 0. Prereqs: Python 3.10+ and Node 18+ (for npx MCP servers)
git clone <repo-url> && cd awesome-llm-apps

# 1. Pinned MCP environment (~2 min)
python -m venv .venv-mcp
.\.venv-mcp\Scripts\pip install "streamlit>=1.28" "agno==2.9.0" "mcp>=1.28.1,<2" openai python-dotenv sqlalchemy "mcp-agent>=0.0.14" icalendar anthropic pydantic "strands-agents[openai]" google-search-results

# 2. Keys (Gemini example — OpenAI works too, just leave base_url unset)
copy .env.example .env
# edit .env:  OPENAI_API_KEY=AIza...  ·  OPENAI_BASE_URL=...openai/  ·  OPENAI_MODEL=gemini-2.5-flash

# 3. Prove it: all 8 MCP apps boot and serve
python mcp_run_all_venv.py          # expect "8/8 apps serving"

# 4. Open one:  http://127.0.0.1:8501   (GitHub MCP Agent)
```

*(On Linux/macOS swap `.venv-mcp/Scripts/` for `.venv-mcp/bin/` and `copy` for `cp`.)*

---

<a id="env-variables"></a>
## 02 · 🔑 Environment Variables

| Variable | Used by | Required? | Notes |
|----------|---------|-----------|-------|
| `OPENAI_API_KEY` | All 8 MCP apps (LLM brain) | ✅ | Works with OpenAI **or** Gemini keys |
| `OPENAI_BASE_URL` | 6 patched apps + browser config | for Gemini | `https://generativelanguage.googleapis.com/v1beta/openai/` |
| `OPENAI_MODEL` | Same, when `base_url` is set | for Gemini | e.g. `gemini-2.5-flash` |
| `ANTHROPIC_API_KEY` | Router app only | for that app | Router is hardwired to Claude models |
| `GITHUB_TOKEN` | GitHub + Multi MCP agents | for GitHub tools | repo-scope personal access token |
| `NOTION_API_KEY` | Notion MCP agent | for that app | Internal integration token |
| `GOOGLE_MAPS_API_KEY` | Travel planner | for that app | Only the maps step needs it |
| `MCP_SERVER_URL` | Remote MCP bridge | optional | Defaults to the hosted Context7 server |

Sidebar fields in each Streamlit UI mirror these — typed values win over `.env`.

---

<a id="troubleshooting"></a>
## 03 · ❓ Troubleshooting & FAQ

| Symptom | Cause → Fix |
|---------|-------------|
| `ImportError: cannot import name 'MultiMCPTools'` | Global Python has agno 3.x → run everything from `.venv-mcp` (pinned to agno 2.9.0) |
| MCP app starts but query returns `Error: ...401...` | Missing/invalid LLM key → put it in `.env` **and** restart the launcher (it loads `.env` at startup) |
| `WinError 32 / file in use` after a venv install | A background pip is still writing → `Stop-Process -Id <pip-pid>` and re-run the install |
| `npx` server fails to start | No Node 18+ on PATH, or first-run download is slow → `npx -y @modelcontextprotocol/server-github` once manually to prime the cache |
| GitHub MCP agent says token missing | Docker required (the agent runs `ghcr.io/github/github-mcp-server`) → install Docker Desktop and keep it running |
| One port (e.g. 8502) already in use | Kill the stale process: `Stop-Process -Id (Get-NetTCPConnection -LocalPort 8502).OwningProcess` |
| Demo suite stalls at a prompt | Demos are non-interactive-safe, but in a bare terminal press Enter at prompts (or run via `run_all_demos.py`, which captures output) |
| Gemini 404 / model error | `OPENAI_MODEL` doesn't match a model on Google's endpoint → use `gemini-2.5-flash` (or list models at `ai.google.dev`) |

**FAQ**

- **Why two environments (global + `.venv-mcp`)?** — The demo suite needs only stdlib + optional mock fallbacks, so it runs anywhere. The MCP apps need exact agno 2.x / mcp 1.x versions; the pinned venv guarantees that regardless of your global Python.
- **Can I use a local LLM (Ollama)?** — Yes, same mechanism: `OPENAI_BASE_URL=http://localhost:11434/v1`, `OPENAI_MODEL=llama3.2`, any non-empty `OPENAI_API_KEY`.
- **Do I need a browser to use the MCP apps?** — No: they're headless-testable (health check is HTTP), but the UI is Streamlit, so queries are entered there.
- **How do I add a new app to the catalog?** — Drop it in the right category folder, run `python index_apps.py`, then `python generate_readme_catalog.py`.

---

<a id="future-scope"></a>
## 04 · 🔭 Future Scope

Roadmap — each item is scoped against a real gap in today's repo, ordered by effort.

**Near-term (this quarter)**

- [ ] **Live-LLM CI** — extend `lab-ci.yml` with a 4th job that runs one real query per agent using repo secrets (`OPENAI_API_KEY` or the Gemini pair), so "scaffolding works" upgrades to "agents answer".
- [ ] **Un-hardwire the router** — `multi_mcp_agent_router` is the only app locked to Anthropic (`claude-sonnet-5-5`); apply the same `OPENAI_BASE_URL`/`OPENAI_MODEL` env layer used in the other 6 apps (or add a provider picker in its UI).
- [ ] **MCP screenshot gallery** — the Showcase table has a placeholder for the 8 Streamlit apps; capture each running UI to `docs/showcase/` and add it to the grid.
- [ ] **`.env` preflight check** — `mcp_run_all_venv.py` prints which key/base_url are active; add a non-zero exit with a clear message when `OPENAI_API_KEY` is missing for a live run.

**Mid-term (2–3 quarters)**

- [ ] **Containerize the suite** — a `Dockerfile` + `docker-compose.yml` that spins up all 8 apps + Docker (for the GitHub MCP server) + a reverse proxy in one `docker compose up`; systemd unit becomes optional.
- [ ] **Provider matrix** — document + CI-test a second LLM provider end-to-end (Ollama local or Anthropic) to prove the OpenAI-compatible layer is provider-agnostic, not just Gemini-friendly.
- [ ] **Per-app requirements** — `app_index.json` tracks `has_requirements`; surface a one-click `install` step in `navigator.py` so any of the 238 apps can be launched from the CLI with its own deps resolved.
- [ ] **Observability** — wire the OpenAI SDK/Strands/Agno apps into one trace view (OpenTelemetry or LangSmith), with a single "which MCP tools were called" panel per run.

**Long-term (this year)**

- [ ] **Unified gateway** — a single FastAPI/Gradio front door that routes to the right agent (replacing the per-app router) and exposes all 8 MCP apps under one chat surface with per-app auth profiles.
- [ ] **Agent-to-agent composition** — treat the 55 Multi-agent Teams + 8 MCP apps as a typed tool registry, so a planner agent can delegate to travel-planner / github / notion sub-agents via MCP.
- [ ] **Benchmarks & regression** — a repeatable eval harness (cost, latency, tool-call success rate) run on each `main` push, with results published to a dashboard.
- [ ] **Self-healing setup** — a `make doctor` / `python doctor.py` that detects version drift (agno/mcp), missing Node/Docker, and key misconfig, and prints the exact fix — turning the Troubleshooting table into a runnable check.

> Contribute any of these: open an issue first (see `.github/ISSUE_TEMPLATE/`), label it `roadmap`, and PRs are welcome.

---

<a id="workflow"></a>
## 05 · 🗺️ Workflow Diagram

```mermaid
flowchart TD
    A["1 · SETUP<br/>clone the repo + install prerequisites"] --> B["2 · ORGANIZE<br/>238 apps in 15 category folders<br/>app_index.json + APP_REGISTRY.md"]
    B --> C["3 · ENVIRONMENT<br/>Global Python 3.x<br/>.venv-mcp pinned venv<br/>Node + npx · Docker"]
    C --> D["4 · KEYS (.env)<br/>OPENAI_API_KEY or Gemini<br/>+ optional tool-service keys"]
    D --> E["5 · DEMO SUITE<br/>python run_all_demos.py<br/>7 scripted demos, 15 categories"]
    E --> F["6 · TESTS<br/>pytest mcp_ai_agents<br/>36 passed + 5 subtests"]
    F --> G["7 · MCP SUITE<br/>python mcp_run_all_venv.py --keep<br/>8 Streamlit apps, ports 8501–8508"]
    G --> H["8 · VERIFY<br/>HTTP 200 health check<br/>live agent query per app"]
    H --> I["9 · PUSH<br/>git add · commit · push"]
    I -.->|iterate| E

    D -.->|Gemini recipe| D2["OPENAI_BASE_URL=<br/>generativelanguage.googleapis.com<br/>/v1beta/openai/<br/>OPENAI_MODEL=gemini-2.5-flash"]

    classDef prep fill:#0f1c2e,stroke:#3b82f6,color:#cbd5ff;
    classDef keys fill:#3b1d4a,stroke:#a855f7,color:#f0d4ff;
    classDef run fill:#0b2e2a,stroke:#10b981,color:#a7f3d0;
    classDef verify fill:#3a2a12,stroke:#f59e0b,color:#fde68a;
    classDef ship fill:#1e3a5f,stroke:#38bdf8,color:#bae6fd;
    classDef gem fill:#2d0f2e,stroke:#ec4899,color:#f9a8d4;

    class A,B,C prep;
    class D,D2 keys;
    class E,F,G run;
    class H verify;
    class I ship;
```

---

<a id="layout"></a>
## 06 · 📁 Repository Layout

| Path | What it is |
|------|-----------|
| `agent_skills/` | Agent Skills (9 apps) |
| `starter_ai_agents/` | Starter AI Agents |
| `advanced_ai_agents/` | Advanced AI Agents + Multi-agent Teams (largest area) |
| `always_on_agents/` | Always-on Agents |
| `generative_ui_agents/` | Generative UI & Agentic Frontends |
| `voice_ai_agents/` | Voice AI Agents |
| `mcp_ai_agents/` | MCP AI Agents (8 apps, the flagship suite) |
| `rag_tutorials/` | RAG (Retrieval Augmented Generation) |
| `advanced_llm_apps/` | Standalone Apps & Tools · LLM Apps with Memory · Chat with X · LLM Optimization · Fine-tuning |
| `ai_agent_framework_crash_course/` | AI Agent Framework Crash Courses |
| `app_index.json` · `APP_REGISTRY.md` | Machine index + human-readable registry of all 238 apps |
| `navigator.py` | Interactive CLI browser for exploring any app on demand |
| `demo_*.py` · `run_all_demos.py` | Automated demo suite covering all 15 categories |
| `mcp_run_all_venv.py` · `MCP_RUN_GUIDE.md` | Launch/health-check all 8 MCP apps in the pinned venv |
| `.env.example` | API-key template (OpenAI **or** Gemini) |

**15 categories** — Multi-agent Teams (55) · Framework Crash Courses (48) · RAG (27) ·
Advanced (25) · Starter (17) · Generative UI (13) · Standalone (12) · Agent Skills (9) ·
MCP (8) · Chat with X (7) · Memory (7) · Voice (4) · Always-on (2) · Fine-tuning (2) · Optimization (2)

---

<a id="showcase"></a>
## 07 · 🖼️ Showcase

Real demos & diagrams from the apps in this repo (all paths are in-tree, so they render on GitHub):

| | |
|---|---|
| ![Generative UI — AI Knowledge Explorer](generative_ui_agents/ai-knowledge-explorer/demo.gif) | ![Streaming AI Chatbot](advanced_llm_apps/chat_with_X_tutorials/streaming_ai_chatbot/docs/images/streaming-ai-chatbot.gif) |
| **Generative UI** — AI Knowledge Explorer live demo (`generative_ui_agents/ai-knowledge-explorer/`) | **Chat with X** — streaming AI chatbot demo (`advanced_llm_apps/chat_with_X_tutorials/streaming_ai_chatbot/`) |
| ![Chat with Tarots](advanced_llm_apps/chat-with-tarots/data/readme/TheMagicianAI.gif) | ![Earnings Call Analyst — architecture](advanced_ai_agents/single_agent_apps/earnings_call_analyst_agent/assets/earnings-call-analyst-agent-architecture.png) |
| **Chat with X** — AI tarot reading over images (`advanced_llm_apps/chat-with-tarots/`) | **Advanced** — earnings call analyst agent architecture (`advanced_ai_agents/single_agent_apps/earnings_call_analyst_agent/`) |
| ![Multimodal Agentic RAG — architecture](rag_tutorials/multimodal_agentic_rag/assets/multimodal-agentic-rag-architecture.png) | ![Multimodal Video Moment Finder](advanced_llm_apps/multimodal_video_moment_finder/assets/hero_banner.png) |
| **RAG** — multimodal agentic RAG pipeline (`rag_tutorials/multimodal_agentic_rag/`) | **Memory** — multimodal video moment finder (`advanced_llm_apps/multimodal_video_moment_finder/`) |
| ![Always-on HN Briefing Agent](always_on_agents/always_on_hn_briefing_agent/assets/always-on-hn-briefing-agent.png) | ![Voice — Insurance Claim Live Agent Team](voice_ai_agents/insurance_claim_live_agent_team/assets/insurance-claim-live-agent-team-notebook.png) |
| **Always-on** — Hacker News briefing agent (`always_on_agents/always_on_hn_briefing_agent/`) | **Voice** — insurance claim live agent team (`voice_ai_agents/insurance_claim_live_agent_team/`) |
| ![AI Speech Trainer — home](advanced_ai_agents/multi_agent_apps/ai_speech_trainer_agent/visuals/home.png) | ![AI Speech Trainer — feedback](advanced_ai_agents/multi_agent_apps/ai_speech_trainer_agent/visuals/feedback.png) |
| **Multi-agent Teams** — AI speech trainer: home screen & feedback loop (`advanced_ai_agents/multi_agent_apps/ai_speech_trainer_agent/`) | |

**MCP suite** — the 8 apps under `mcp_ai_agents/` are Streamlit UIs; launch them with
`python mcp_run_all_venv.py` and open ports 8501–8508 (screenshots belong in this gallery —
drop a `.png` per app in `docs/showcase/` and add it to the table above).

---

<a id="setup"></a>
## 08 · ⚙️ Setup (Procedure)

**Prerequisites:** Python 3.10+ (3.14 tested), Node.js 18+ (for `npx` MCP servers), Docker (GitHub MCP server), ~2 GB disk.

### Step 1 — Global environment

```powershell
pip install streamlit openai anthropic pydantic pytest
```

### Step 2 — Pinned MCP venv (dedicated, so version drift can't break the MCP apps)

```powershell
python -m venv .venv-mcp
.\.venv-mcp\Scripts\pip install "streamlit>=1.28.0" "agno==2.9.0" "mcp>=1.28.1,<2" `
  "openai" "python-dotenv" "sqlalchemy" "mcp-agent>=0.0.14" "icalendar" `
  "anthropic" "pydantic" "strands-agents[openai]" "google-search-results"
```

> **Why a dedicated venv?** The global env may have agno 3.x (which removed `MultiMCPTools`) and
> mcp 2.x. The MCP apps target agno 2.x + mcp 1.x, so `.venv-mcp` pins exact versions and keeps
> every app working together. The venv is git-ignored — recreate it after a fresh clone.

### Step 3 — API keys (Protocol)

```powershell
copy .env.example .env    # then edit .env
```

**Option A — OpenAI (default):** set `OPENAI_API_KEY=sk-...`

**Option B — Gemini (drop-in, no code changes):**

```ini
OPENAI_API_KEY=AIzaSy...your-gemini-key
OPENAI_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
OPENAI_MODEL=gemini-2.5-flash
```

6 of the 8 MCP apps speak the OpenAI wire protocol, so `OPENAI_BASE_URL` + `OPENAI_MODEL`
redirects them to Gemini's OpenAI-compatible endpoint. The 8th app in the browser suite reads
the same pair from its `mcp_agent.config.yaml` `openai:` block. One app
(`multi_mcp_agent_router`) is hardwired to Anthropic and needs an Anthropic key.

**Key protocol:**
- `.env` is git-ignored; **never commit keys**. `.env.example` (key-less) is committed.
- Keys stay local. Paste them into `.env` (loaded by `mcp_run_all_venv.py` automatically) or into
  each app's Streamlit sidebar input field.
- Optional tool-service keys: `GITHUB_TOKEN` (GitHub agent), `NOTION_API_KEY` (Notion agent),
  `GOOGLE_MAPS_API_KEY` (travel planner's maps step). Apps load without them; only the
  tool-calling features need them.

---

<a id="run"></a>
## 09 · ▶️ Run (Process)

### A. Master demo suite (all 15 categories, scripted, non-interactive)

```powershell
python run_all_demos.py
# 7 demo modules execute in sequence; expect 7/7 SUCCESS
```

| Demo | Covers |
|------|--------|
| `demo_agent_skills.py` | Agent Skills (scope-creep detector, first-reader, thinking-out-loud, project graveyard) |
| `demo_memory_chat.py` | LLM Apps with Memory + Chat with X (keyword RAG over PDF/DB) |
| `demo_remaining_categories.py` | Starter, Advanced, Always-on, Standalone, Optimization, Fine-tuning, Framework Crash Courses |
| `demo_voice_agent.py` | Voice AI Agents (Paris itinerary fallback when non-interactive) |
| `demo_rag_agent.py` | RAG with real FAISS vector search over three scripted queries |
| `demo_mcp_agent.py` | MCP agent patterns |
| `demo_generative_ui.py` | Generative UI — emits HTML for dashboard/form/table/card components |

Explore on demand: `python navigator.py` (interactive app browser).

### B. Generative UI preview

```powershell
python demo_generative_ui.py
start generated_ui_preview.html     # or open in any browser
```

### C. All 8 MCP apps

```powershell
python mcp_run_all_venv.py             # launch → health-check → stop
python mcp_run_all_venv.py --keep      # launch and stay running (Ctrl+C stops all)
```

| Port | App | LLM | Extra key |
|------|-----|-----|-----------|
| 8501 | Github Mcp Agent | ✅ Gemini/OpenAI | `GITHUB_TOKEN` |
| 8502 | Multi Mcp Agent | ✅ | — |
| 8503 | Dependency Upgrade Advisor | ✅ | — (Context7/DeepWiki are public) |
| 8504 | Notion Mcp Agent | ✅ | `NOTION_API_KEY` |
| 8505 | Openai Remote Mcp Bridge | ✅ | — |
| 8506 | Multi Mcp Agent Router | ❌ Anthropic-only | `ANTHROPIC_API_KEY` |
| 8507 | Ai Travel Planner Team | ✅ | `GOOGLE_MAPS_API_KEY` |
| 8508 | Browser Mcp Agent | ✅ (via `mcp_agent.config.yaml`) | — |

Single app:

```powershell
.\.venv-mcp\Scripts\python.exe -m streamlit run mcp_ai_agents\github_mcp_agent\github_agent.py
```

### D. Tests

```powershell
.\.venv-mcp\Scripts\python.exe -m pytest mcp_ai_agents -v     # 36 passed + 5 subtests
pytest test_demos.py -q                                        # demo-suite unit checks
```

---

<a id="deployment"></a>
## 10 · 🚀 Deployment

### 1. CI/CD pipeline (GitHub Actions — `lab-ci.yml`)

This repo ships a lab-owned workflow that runs on every **push to `main`** and **PR**:

```mermaid
flowchart LR
    P["push / PR"] --> J1["① demo-suite<br/>run_all_demos.py<br/>7/7 scripted demos"]
    P --> J2["② mcp-tests<br/>pytest mcp_ai_agents<br/>pinned deps (agno 2.9.0, mcp 1.x)"]
    P --> J3["③ launch-check<br/>mcp_run_all.py headless<br/>8 apps → HTTP 200 on 8501-8508"]

    classDef trigger fill:#3a2a12,stroke:#f59e0b,color:#fde68a;
    classDef job1 fill:#0b2e2a,stroke:#10b981,color:#a7f3d0;
    classDef job2 fill:#0f1c2e,stroke:#3b82f6,color:#cbd5ff;
    classDef job3 fill:#2d0f2e,stroke:#ec4899,color:#f9a8d4;
    class P trigger;
    class J1 job1;
    class J2 job2;
    class J3 job3;
```

| Job | Proves | Secrets needed |
|-----|--------|----------------|
| `demo-suite` | All 15 category demos pass end-to-end on a clean machine | none |
| `mcp-tests` | Full MCP test suite passes with pinned versions | none |
| `launch-check` | All 8 Streamlit apps boot and serve HTTP 200 | none (Node for `npx` MCP servers) |

All three jobs are **secret-free by design**: they verify the scaffolding deploys; LLM calls stay optional.
To also exercise a live agent loop, add your key as a repo secret and extend a job:

```yaml
env:
  OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}   # or the Gemini pair:
  OPENAI_BASE_URL: "https://generativelanguage.googleapis.com/v1beta/openai/"
  OPENAI_MODEL: "gemini-2.5-flash"
```

> Note: the repo also inherits upstream CI files (`.github/workflows/app-ci.yml` etc.) from
> the source project — `lab-ci.yml` is the lab's own pipeline.

### 2. Deploy the MCP suite to a server

The 8 apps are standard Streamlit servers — any host with Python 3.10+ works.

```bash
# on the server
git clone <repo-url> && cd awesome-llm-apps
python -m venv .venv-mcp && .venv-mcp/bin/pip install \
  "streamlit>=1.28" "agno==2.9.0" "mcp>=1.28.1,<2" openai python-dotenv sqlalchemy \
  "mcp-agent>=0.0.14" icalendar anthropic pydantic "strands-agents[openai]" google-search-results
cp .env.example .env && $EDITOR .env     # add keys — .env never enters git
python mcp_run_all_venv.py --keep         # all 8 up on 8501-8508
```

**Keep it running + auto-restart (systemd unit):**

```ini
# /etc/systemd/system/llm-lab.service
[Unit]
Description=LLM Excellence Lab — MCP suite
[Service]
WorkingDirectory=/opt/awesome-llm-apps
ExecStart=/opt/awesome-llm-apps/.venv-mcp/bin/python mcp_run_all_venv.py --keep
Restart=always
[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable --now llm-lab
```

**Expose it:**
- Dev: `ngrok http 8501` (or run the apps on one port and use `--server.port`)
- Prod: put a reverse proxy (nginx/caddy) in front of `127.0.0.1:8501-8508` and enable TLS
- The Docker MCP server for the GitHub agent needs Docker available on the host

### 3. Keys in production (protocol)

| Environment | Where keys live | Why |
|-------------|-----------------|-----|
| Developer machine | `.env` (git-ignored) or Streamlit sidebar | convenience, per-user |
| CI (GitHub Actions) | **Repo secrets** → `env:` block in `lab-ci.yml` | never in code |
| Server | `.env` in the app dir (file perms `600`) | `mcp_run_all_venv.py` loads it automatically |

Rules:
- `.env` is git-ignored at the repo root — verify with `git check-ignore .env`
- Never paste keys into committed files, commit messages, or PR descriptions
- Gemini: `OPENAI_API_KEY` + `OPENAI_BASE_URL` + `OPENAI_MODEL` **together** (all three)
- The router app (`multi_mcp_agent_router`) additionally needs `ANTHROPIC_API_KEY` if live queries are expected

### 4. Deployment checklist

- [ ] `python run_all_demos.py` → 7/7 SUCCESS
- [ ] `pytest mcp_ai_agents` → 36 + 5 subtests pass
- [ ] `python mcp_run_all_venv.py` → 8/8 UP (HTTP 200)
- [ ] `.env` created with provider keys; `git check-ignore .env` returns `.env`
- [ ] `systemctl status llm-lab` → active (if using the unit above)
- [ ] All 8 UIs reachable through the proxy; one live query per app returns a model answer

---

<a id="protocol"></a>
## 11 · 📋 Protocol Summary (Do / Don't)

| ✅ Do | ❌ Don't |
|-------|----------|
| Keep all MCP work inside `.venv-mcp` | Run MCP apps from the global env (agno/mcp version drift) |
| Put keys in `.env` (git-ignored) or sidebar fields | Commit `.env`, tokens, or any `sk-`/`AIza`/`ghp_` string |
| Set `OPENAI_BASE_URL` **and** `OPENAI_MODEL` together for Gemini | Set only one (endpoint+model must agree) |
| Recreate `.venv-mcp` after a fresh clone | Commit `.venv-mcp/`, `__pycache__/`, `*.db`, logs |
| Run `run_all_demos.py` in a non-interactive shell | Expect interactive prompts in CI (demos fall back to scripted mode automatically) |

---

<a id="ci-reproduction"></a>
## 12 · 🔁 CI / Reproduction Script (one-liner per stage)

```bash
git clone <this-repo> && cd awesome-llm-apps
python -m venv .venv-mcp && .venv-mcp/bin/pip install "streamlit>=1.28" "agno==2.9.0" "mcp>=1.28.1,<2" openai python-dotenv sqlalchemy "mcp-agent>=0.0.14" icalendar anthropic pydantic "strands-agents[openai]" google-search-results
cp .env.example .env && $EDITOR .env                 # add your key (OpenAI or Gemini)
python run_all_demos.py                               # 7/7 SUCCESS
.venv-mcp/bin/python -m pytest mcp_ai_agents -q       # 36 + 5 subtests
python mcp_run_all_venv.py                            # 8/8 UP, HTTP 200
# deploy: push to main → .github/workflows/lab-ci.yml runs demo-suite + mcp-tests + launch-check
#         server: systemd unit `llm-lab` (see Deployment §2) + reverse proxy for TLS
```

*(Windows: replace `.venv-mcp/bin/` with `.\.venv-mcp\Scripts\`.)*

<!-- CATALOG:BEGIN — do not edit between these lines; regenerate with generate_readme_catalog.py -->

<a id="full-app-catalog"></a>
## 13 · 🔗 Full App Catalog — every app, linked

_238 apps across 15 categories — click any name to jump to its source._

<details>
<summary><strong>🤝 Multi-agent Teams</strong> — 55 apps</summary>

- [Adapters](advanced_ai_agents/multi_agent_apps/devpulse_ai/adapters/arxiv.py) — Multi-agent Teams project: adapters
- [Ag2 Adaptive Research Team](advanced_ai_agents/multi_agent_apps/agent_teams/ag2_adaptive_research_team/app.py) — A Streamlit app that blends agent teamwork with agent-enabled routing and fallback, built entirely on AG2.
- [Agents](advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/agents/budget.py) — TripCraft AI uses a sophisticated multi-agent system powered by Agno to create personalized travel experiences. This document explains the different agents and their roles in the system.
- [Agents](advanced_ai_agents/multi_agent_apps/ai_negotiation_battle_simulator/backend/agents/buyer_agent.py) — Multi-agent Teams project: agents
- [Agents](advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/agents/audio_generate_agent.py) — Multi-agent Teams project: agents
- [Agents](advanced_ai_agents/multi_agent_apps/devpulse_ai/agents/relevance_agent.py) — Multi-agent Teams project: agents
- [Ai Aqi Analysis Agent](advanced_ai_agents/multi_agent_apps/ai_aqi_analysis_agent/ai_aqi_analysis_agent_gradio.py) — Multi-agent Teams project: ai_aqi_analysis_agent
- [Ai Codebase Migration Agent](advanced_ai_agents/multi_agent_apps/ai_codebase_migration_agent/app.py) — An AI-powered multi-agent codebase migration assistant built with **LangGraph** and **Streamlit** that plans file-by-file refactoring tasks, performs human-in-the-loop (HITL) risk review, fans out parallel refactoring workers, and aggregates complete diffs with visual risk charts.
- [Ai Competitor Intelligence Agent Team](advanced_ai_agents/multi_agent_apps/agent_teams/ai_competitor_intelligence_agent_team/competitor_agent_team.py) — Multi-agent Teams project: ai_competitor_intelligence_agent_team
- [Ai Domain Deep Research Agent](advanced_ai_agents/multi_agent_apps/ai_domain_deep_research_agent/ai_domain_deep_research_agent.py) — Multi-agent Teams project: ai_domain_deep_research_agent
- [Ai Email Gtm Outreach Agent](advanced_ai_agents/multi_agent_apps/ai_email_gtm_outreach_agent/ai_email_gtm_outreach_agent.py) — Multi-agent Teams project: ai_email_gtm_outreach_agent
- [Ai Finance Agent Team](advanced_ai_agents/multi_agent_apps/agent_teams/ai_finance_agent_team/finance_agent_team.py) — This script demonstrates how to build a team of AI agents that work together as a financial analyst using GPT-4o in just 20 lines of Python code. The system combines web search capabilities with financial data analysis tools to provide comprehensive financial insights.
- [Ai Financial Coach Agent](advanced_ai_agents/multi_agent_apps/ai_financial_coach_agent/ai_financial_coach_agent.py) — Multi-agent Teams project: ai_financial_coach_agent
- [Ai Game Design Agent Team](advanced_ai_agents/multi_agent_apps/agent_teams/ai_game_design_agent_team/game_design_agent_team.py) — Multi-agent Teams project: ai_game_design_agent_team
- [Ai Home Renovation Agent](advanced_ai_agents/multi_agent_apps/ai_home_renovation_agent/agent.py) — Multi-agent Teams project: ai_home_renovation_agent
- [Ai Mental Wellbeing Agent](advanced_ai_agents/multi_agent_apps/ai_mental_wellbeing_agent/ai_mental_wellbeing_agent.py) — The AI Mental Wellbeing Agent Team is a supportive mental health assessment and guidance system powered by [AG2](https://github.com/ag2ai/ag2?tab=readme-ov-file)(formerly AutoGen)'s AI Agent framework. This app provides personalized mental health support through the coordination of specialized AI ag
- [Ai Real Estate Agent Team](advanced_ai_agents/multi_agent_apps/agent_teams/ai_real_estate_agent_team/ai_real_estate_agent_team.py) — Multi-agent Teams project: ai_real_estate_agent_team
- [Ai Recruitment Agent Team](advanced_ai_agents/multi_agent_apps/agent_teams/ai_recruitment_agent_team/ai_recruitment_agent_team.py) — A Streamlit application that simulates a full-service recruitment team using multiple AI agents to automate and streamline the hiring process. Each agent represents a different recruitment specialist role - from resume analysis and candidate evaluation to interview scheduling and communication - wor
- [Ai Sales Intelligence Agent Team](advanced_ai_agents/multi_agent_apps/agent_teams/ai_sales_intelligence_agent_team/agent.py) — A multi-agent AI pipeline that generates competitive sales battle cards in real-time, built with [Google ADK](https://google.github.io/adk-docs/) and Gemini 3.
- [Ai Self Evolving Agent](advanced_ai_agents/multi_agent_apps/ai_self_evolving_agent/ai_Self-Evolving_agent.py) — A multi-agent app built on [EvoAgentX](https://github.com/ANative-Lab/EvoAgentX) that turns a
- [Ai Seo Audit Team](advanced_ai_agents/multi_agent_apps/agent_teams/ai_seo_audit_team/agent.py) — Multi-agent Teams project: ai_seo_audit_team
- [Ai Services Agency](advanced_ai_agents/multi_agent_apps/agent_teams/ai_services_agency/agency.py) — An AI application that simulates a full-service digital agency using multiple AI agents to analyze and plan software projects. Each agent represents a different role in the project lifecycle, from strategic planning to technical implementation.
- [Ai Teaching Agent Team](advanced_ai_agents/multi_agent_apps/agent_teams/ai_teaching_agent_team/teaching_agent_team.py) — Multi-agent Teams project: ai_teaching_agent_team
- [Ai Vc Due Diligence Agent Team](advanced_ai_agents/multi_agent_apps/agent_teams/ai_vc_due_diligence_agent_team/agent.py) — A multi-agent AI pipeline for startup investment analysis, built with [Google ADK](https://google.github.io/adk-docs/), Gemini 3 Pro, Gemini 3 Flash and Nano Banana Pro.
- [Api](advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/api/app.py) — Multi-agent Teams project: api
- [Client](advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/client/package.json) — This is a [Next.js](https://nextjs.org) project bootstrapped with [`create-next-app`](https://nextjs.org/docs/app/api-reference/cli/create-next-app).
- [Config](advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/config/llm.py) — Multi-agent Teams project: config
- [Config](advanced_ai_agents/multi_agent_apps/ai_negotiation_battle_simulator/backend/config/personalities.py) — Multi-agent Teams project: config
- [Db](advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/db/agent_config_v2.py) — Multi-agent Teams project: db
- [Frontend](advanced_ai_agents/multi_agent_apps/ai_negotiation_battle_simulator/frontend/package.json) — Multi-agent Teams project: frontend
- [Llm Panel Agent Team](advanced_ai_agents/multi_agent_apps/agent_teams/llm_panel_agent_team/llm_panel_agent_team.py) — Several models review the same thing independently, then argue about it. One script, one
- [Local Ai Legal Agent Team](advanced_ai_agents/multi_agent_apps/agent_teams/ai_legal_agent_team/local_ai_legal_agent_team/local_legal_agent.py) — Multi-agent Teams project: local_ai_legal_agent_team
- [Models](advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/models/flight.py) — Multi-agent Teams project: models
- [Models](advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/models/article_schemas.py) — Multi-agent Teams project: models
- [Multi Agent Researcher](advanced_ai_agents/multi_agent_apps/multi_agent_researcher/research_agent.py) — Multi-agent Teams project: multi_agent_researcher
- [Multi Agent Trust Layer](advanced_ai_agents/multi_agent_apps/multi_agent_trust_layer/multi_agent_trust_layer.py) — Learn how to build a trust layer for multi-agent systems that enables secure delegation, trust scoring, and policy enforcement between AI agents.
- [Multimodal Coding Agent Team](advanced_ai_agents/multi_agent_apps/agent_teams/multimodal_coding_agent_team/ai_coding_agent_o3.py) — An AI Powered Streamlit application that serves as your personal coding assistant, powered by multiple Agents built on the new o3-mini model. You can also upload an image of a coding problem or describe it in text, and the AI agent will analyze, generate an optimal solution, and execute it in a sand
- [Multimodal Design Agent Team](advanced_ai_agents/multi_agent_apps/agent_teams/multimodal_design_agent_team/design_agent_team.py) — Multi-agent Teams project: multimodal_design_agent_team
- [Multimodal Uiux Feedback Agent Team](advanced_ai_agents/multi_agent_apps/agent_teams/multimodal_uiux_feedback_agent_team/agent.py) — Multi-agent Teams project: multimodal_uiux_feedback_agent_team
- [Pages](advanced_ai_agents/multi_agent_apps/ai_speech_trainer_agent/frontend/pages/1 - Feedback.py) — Multi-agent Teams project: pages
- [Pipeline](advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/pipeline/image_generate_agent.py) — Multi-agent Teams project: pipeline
- [Processors](advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/processors/ai_analysis_processor.py) — Multi-agent Teams project: processors
- [Product Launch Intelligence Agent](advanced_ai_agents/multi_agent_apps/product_launch_intelligence_agent/product_launch_intelligence_agent.py) — Multi-agent Teams project: product_launch_intelligence_agent
- [Repository](advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/repository/plan_task_repository.py) — Multi-agent Teams project: repository
- [Router](advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/router/plan.py) — Multi-agent Teams project: router
- [Routers](advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/routers/article_router.py) — Multi-agent Teams project: routers
- [Services](advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/services/db_service.py) — Multi-agent Teams project: services
- [Services](advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/services/article_service.py) — Multi-agent Teams project: services
- [Slack](advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/integrations/slack/chat.py) — Multi-agent Teams project: slack
- [Social](advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/social/browser.py) — Multi-agent Teams project: social
- [Tools](advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/tools/google_flight.py) — Multi-agent Teams project: tools
- [Tools](advanced_ai_agents/multi_agent_apps/ai_speech_trainer_agent/backend/agents/tools/facial_expression_tool.py) — Multi-agent Teams project: tools
- [Trust Gated Agent Team](advanced_ai_agents/multi_agent_apps/trust_gated_agent_team/trust_gated_agents.py) — Build a multi-agent research pipeline where every AI agent must pass a **trust verification** before participating, and every action is recorded in a **hash-chained audit trail** that is independently verifiable.
- [Utils](advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/utils/crawl_url.py) — Multi-agent Teams project: utils
- [Web](advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/web/package.json) — Multi-agent Teams project: web

</details>

<details>
<summary><strong>🎓 AI Agent Framework Crash Courses</strong> — 48 apps</summary>

- [1 Personal Assistant Agent](ai_agent_framework_crash_course/openai_sdk_crash_course/1_starter_agent/1_personal_assistant_agent/agent.py) — A basic personal assistant agent demonstrating the fundamental concepts of agent creation with the OpenAI Agents SDK.
- [10 1 Default Tracing](ai_agent_framework_crash_course/openai_sdk_crash_course/10_tracing_observability/10_1_default_tracing/agent.py) — Demonstrates the built-in automatic tracing system that captures all agent workflow events without any setup required.
- [10 2 Custom Tracing](ai_agent_framework_crash_course/openai_sdk_crash_course/10_tracing_observability/10_2_custom_tracing/agent.py) — Demonstrates advanced tracing patterns including custom traces, spans, and workflow organization for complex multi-agent systems.
- [2 1 Openai Adk Agent](ai_agent_framework_crash_course/google_adk_crash_course/2_model_agnostic_agent/2_1_openai_adk_agent/agent.py) — AI Agent Framework Crash Courses project: 2_1_openai_adk_agent
- [2 1 Support Ticket Agent](ai_agent_framework_crash_course/openai_sdk_crash_course/2_structured_output_agent/2_1_support_ticket_agent/agent.py) — A structured output agent demonstrating Pydantic schema-based responses for customer support ticket creation.
- [2 2 Anthropic Adk Agent](ai_agent_framework_crash_course/google_adk_crash_course/2_model_agnostic_agent/2_2_anthropic_adk_agent/agent.py) — AI Agent Framework Crash Courses project: 2_2_anthropic_adk_agent
- [2 2 Product Review Agent](ai_agent_framework_crash_course/openai_sdk_crash_course/2_structured_output_agent/2_2_product_review_agent/agent.py) — A complex structured output agent demonstrating advanced Pydantic schemas for product review analysis.
- [3 1 Function Tools](ai_agent_framework_crash_course/openai_sdk_crash_course/3_tool_using_agent/3_1_function_tools/agent.py) — Demonstrates custom function tools creation using the `@function_tool` decorator.
- [3 2 Builtin Tools](ai_agent_framework_crash_course/openai_sdk_crash_course/3_tool_using_agent/3_2_builtin_tools/agent.py) — Demonstrates using OpenAI Agents SDK built-in tools like WebSearchTool and CodeInterpreterTool.
- [3 3 Agents As Tools](ai_agent_framework_crash_course/openai_sdk_crash_course/3_tool_using_agent/3_3_agents_as_tools/agent.py) — Demonstrates advanced orchestration patterns where agents are used as tools by other agents.
- [4 1 Execution Methods](ai_agent_framework_crash_course/openai_sdk_crash_course/4_running_agents/4_1_execution_methods/agent.py) — Demonstrates the three execution methods available in the OpenAI Agents SDK: sync, async, and streaming.
- [4 2 Conversation Management](ai_agent_framework_crash_course/openai_sdk_crash_course/4_running_agents/4_2_conversation_management/agent.py) — Demonstrates manual conversation threading with `to_input_list()` and automatic management with Sessions.
- [4 3 Run Configuration](ai_agent_framework_crash_course/openai_sdk_crash_course/4_running_agents/4_3_run_configuration/agent.py) — AI Agent Framework Crash Courses project: 4_3_run_configuration
- [4 4 Streaming Events](ai_agent_framework_crash_course/openai_sdk_crash_course/4_running_agents/4_4_streaming_events/agent.py) — AI Agent Framework Crash Courses project: 4_4_streaming_events
- [5 1 In Memory Conversation Agent](ai_agent_framework_crash_course/google_adk_crash_course/5_memory_agent/5_1_in_memory_conversation_agent/app.py) — Welcome to your first step into session management! This tutorial teaches you how to create an AI agent that can remember conversations within a single session using `InMemorySessionService`.
- [5 2 Persistent Conversation Agent](ai_agent_framework_crash_course/google_adk_crash_course/5_memory_agent/5_2_persistent_conversation_agent/app.py) — Welcome to persistent session management! This tutorial teaches you how to create an AI agent that can remember conversations across multiple sessions using `DatabaseSessionService` with SQLite.
- [5 Context Management](ai_agent_framework_crash_course/openai_sdk_crash_course/5_context_management/agent.py) — Master context-aware agent development with the OpenAI Agents SDK! This tutorial teaches you how to use `RunContextWrapper` to pass custom context objects that enable agents to access user data, session information, and state throughout their execution.
- [6 1 Agent Lifecycle Callbacks](ai_agent_framework_crash_course/google_adk_crash_course/6_callbacks/6_1_agent_lifecycle_callbacks/app.py) — This tutorial demonstrates how to use `before_agent_callback` and `after_agent_callback` to monitor agent execution lifecycle.
- [6 2 Llm Interaction Callbacks](ai_agent_framework_crash_course/google_adk_crash_course/6_callbacks/6_2_llm_interaction_callbacks/app.py) — This tutorial demonstrates how to use `before_model_callback` and `after_model_callback` to monitor LLM requests and responses.
- [6 3 Tool Execution Callbacks](ai_agent_framework_crash_course/google_adk_crash_course/6_callbacks/6_3_tool_execution_callbacks/app.py) — AI Agent Framework Crash Courses project: 6_3_tool_execution_callbacks
- [6 Guardrails Validation](ai_agent_framework_crash_course/openai_sdk_crash_course/6_guardrails_validation/agent.py) — Master AI safety and validation with the OpenAI Agents SDK! This tutorial teaches you how to implement input and output guardrails to create safe, reliable AI agents that validate requests and responses before and after agent execution.
- [7 1 Basic Sessions](ai_agent_framework_crash_course/openai_sdk_crash_course/7_sessions/7_1_basic_sessions/agent.py) — Demonstrates fundamental session memory management with SQLiteSession for automatic conversation history.
- [7 2 Memory Operations](ai_agent_framework_crash_course/openai_sdk_crash_course/7_sessions/7_2_memory_operations/agent.py) — Demonstrates advanced session memory operations including item manipulation, conversation corrections, and session management.
- [7 3 Multi Sessions](ai_agent_framework_crash_course/openai_sdk_crash_course/7_sessions/7_3_multi_sessions/agent.py) — Demonstrates managing multiple concurrent sessions for different users, contexts, and conversation types.
- [7 Plugins](ai_agent_framework_crash_course/google_adk_crash_course/7_plugins/app.py) — AI Agent Framework Crash Courses project: 7_plugins
- [8 1 Basic Handoffs](ai_agent_framework_crash_course/openai_sdk_crash_course/8_handoffs_delegation/8_1_basic_handoffs/agent.py) — Demonstrates fundamental agent-to-agent task delegation using the OpenAI Agents SDK handoff system.
- [8 2 Advanced Handoffs](ai_agent_framework_crash_course/openai_sdk_crash_course/8_handoffs_delegation/8_2_advanced_handoffs/agent.py) — Demonstrates advanced handoff configuration including callbacks, structured inputs, and custom tool naming.
- [9 1 Parallel Execution](ai_agent_framework_crash_course/openai_sdk_crash_course/9_multi_agent_orchestration/9_1_parallel_execution/agent.py) — Demonstrates running multiple agents simultaneously using `asyncio.gather()` for improved performance and quality through diversity.
- [9 1 Sequential Agent](ai_agent_framework_crash_course/google_adk_crash_course/9_multi_agent_patterns/9_1_sequential_agent/app.py) — AI Agent Framework Crash Courses project: 9_1_sequential_agent
- [9 2 Agents As Tools](ai_agent_framework_crash_course/openai_sdk_crash_course/9_multi_agent_orchestration/9_2_agents_as_tools/agent.py) — Demonstrates advanced orchestration patterns where specialized agents are used as function tools by orchestrator agents.
- [9 2 Loop Agent](ai_agent_framework_crash_course/google_adk_crash_course/9_multi_agent_patterns/9_2_loop_agent/app.py) — AI Agent Framework Crash Courses project: 9_2_loop_agent
- [9 3 Parallel Agent](ai_agent_framework_crash_course/google_adk_crash_course/9_multi_agent_patterns/9_3_parallel_agent/app.py) — AI Agent Framework Crash Courses project: 9_3_parallel_agent
- [Calculator Agent](ai_agent_framework_crash_course/google_adk_crash_course/4_tool_using_agent/4_2_function_tools/calculator_agent/agent.py) — AI Agent Framework Crash Courses project: calculator_agent
- [Code Exec Agent](ai_agent_framework_crash_course/google_adk_crash_course/4_tool_using_agent/4_1_builtin_tools/code_exec_agent/agent.py) — AI Agent Framework Crash Courses project: code_exec_agent
- [Creative Writing Agent](ai_agent_framework_crash_course/google_adk_crash_course/1_starter_agent/creative_writing_agent/agent.py) — AI Agent Framework Crash Courses project: creative_writing_agent
- [Crewai Agent](ai_agent_framework_crash_course/google_adk_crash_course/4_tool_using_agent/4_3_thirdparty_tools/crewai_agent/agent.py) — AI Agent Framework Crash Courses project: crewai_agent
- [Customer Support Agent](ai_agent_framework_crash_course/google_adk_crash_course/3_structured_output_agent/3_1_customer_support_ticket_agent/customer_support_agent/agent.py) — AI Agent Framework Crash Courses project: customer_support_agent
- [Email Generator Agent](ai_agent_framework_crash_course/google_adk_crash_course/3_structured_output_agent/3_2_email_agent/email_generator_agent/agent.py) — AI Agent Framework Crash Courses project: email_generator_agent
- [Filesystem Agent](ai_agent_framework_crash_course/google_adk_crash_course/4_tool_using_agent/4_4_mcp_tools/filesystem_agent/agent.py) — This example demonstrates how to connect an ADK agent to a **filesystem MCP server** using the `MCPToolset`. The agent can perform file operations like reading, writing, and listing files through the Model Context Protocol.
- [Firecrawl Agent](ai_agent_framework_crash_course/google_adk_crash_course/4_tool_using_agent/4_4_mcp_tools/firecrawl_agent/agent.py) — Welcome to the **Firecrawl MCP Agent**! This powerful agent demonstrates how to integrate Firecrawl's advanced web scraping capabilities with Google ADK through the Model Context Protocol (MCP).
- [Langchain Agent](ai_agent_framework_crash_course/google_adk_crash_course/4_tool_using_agent/4_3_thirdparty_tools/langchain_agent/agent.py) — AI Agent Framework Crash Courses project: langchain_agent
- [Multi Agent Researcher](ai_agent_framework_crash_course/google_adk_crash_course/8_simple_multi_agent/multi_agent_researcher/agent.py) — AI Agent Framework Crash Courses project: multi_agent_researcher
- [Multi Agent Web Researcher](ai_agent_framework_crash_course/google_adk_crash_course/adk_yaml_examples/multi_agent_web_research_team/multi_agent_web_researcher/__init__.py) — AI Agent Framework Crash Courses project: multi_agent_web_researcher
- [Realtime](ai_agent_framework_crash_course/openai_sdk_crash_course/11_voice/realtime/agent.py) — A basic realtime voice agent example using OpenAI's Realtime API. This demonstrates the core components for ultra-low latency voice conversations with minimal setup.
- [Search Agent](ai_agent_framework_crash_course/google_adk_crash_course/4_tool_using_agent/4_1_builtin_tools/search_agent/agent.py) — AI Agent Framework Crash Courses project: search_agent
- [Static](ai_agent_framework_crash_course/openai_sdk_crash_course/11_voice/static/agent.py) — A complete voice interaction example using the OpenAI Agents SDK with pre-recorded audio input. This demonstrates the basic voice pipeline workflow with speech-to-text, agent processing, and text-to-speech capabilities.
- [Streamed](ai_agent_framework_crash_course/openai_sdk_crash_course/11_voice/streamed/agent.py) — A real-time voice interaction example using the OpenAI Agents SDK with continuous audio streaming. This demonstrates advanced voice pipeline capabilities with live speech detection, real-time processing, and turn-based conversation management.
- [Utility Agent](ai_agent_framework_crash_course/google_adk_crash_course/4_tool_using_agent/4_2_function_tools/utility_agent/agent.py) — AI Agent Framework Crash Courses project: utility_agent

</details>

<details>
<summary><strong>🔎 RAG (Retrieval Augmented Generation)</strong> — 27 apps</summary>

- [Agentic Rag Agent](rag_tutorials/multimodal_agentic_rag/backend/agentic_rag_agent/agent.py) — RAG (Retrieval Augmented Generation) project: agentic_rag_agent
- [Agentic Rag Embedding Gemma](rag_tutorials/agentic_rag_embedding_gemma/agentic_rag_embeddinggemma.py) — RAG (Retrieval Augmented Generation) project: agentic_rag_embedding_gemma
- [Agentic Rag Gpt5](rag_tutorials/agentic_rag_gpt5/agentic_rag_gpt5.py) — RAG (Retrieval Augmented Generation) project: agentic_rag_gpt5
- [Agentic Rag With Reasoning](rag_tutorials/agentic_rag_with_reasoning/rag_reasoning_agent.py) — RAG (Retrieval Augmented Generation) project: agentic_rag_with_reasoning
- [Agentic Typed Rag Pydanticai](rag_tutorials/agentic_typed_rag_pydanticai/app.py) — This Streamlit app answers questions from uploaded PDFs or a documentation URL.
- [Ai Blog Search](rag_tutorials/ai_blog_search/app.py) — RAG (Retrieval Augmented Generation) project: ai_blog_search
- [App](rag_tutorials/agentic_rag_math_agent/app/benchmark.py) — RAG (Retrieval Augmented Generation) project: app
- [Autonomous Rag](rag_tutorials/autonomous_rag/autorag.py) — **🎓 FREE Step-by-Step Tutorial**
- [Contextualai Rag Agent](rag_tutorials/contextualai_rag_agent/contextualai_rag_agent.py) — A Streamlit app that integrates Contextual AI's managed RAG platform. Create a datastore, ingest documents, spin up an agent, and chat grounded on your data.
- [Corrective Rag](rag_tutorials/corrective_rag/corrective_rag.py) — A sophisticated Retrieval-Augmented Generation (RAG) system that implements a corrective multi-stage workflow using LangGraph. This system combines document retrieval, relevance grading, query transformation, and web search to provide comprehensive and accurate responses.
- [Data](rag_tutorials/agentic_rag_math_agent/data/load_gsm8k_data.py) — RAG (Retrieval Augmented Generation) project: data
- [Deepseek Local Rag Agent](rag_tutorials/deepseek_local_rag_agent/deepseek_rag_agent.py) — RAG (Retrieval Augmented Generation) project: deepseek_local_rag_agent
- [Frontend](rag_tutorials/multimodal_agentic_rag/frontend/package.json) — RAG (Retrieval Augmented Generation) project: frontend
- [Gemini Agentic Rag](rag_tutorials/gemini_agentic_rag/agentic_rag_gemini.py) — A RAG Agentic system built with the new Gemini 2.0 Flash Thinking model and gemini-exp-1206, Qdrant for vector storage, and Agno for agent orchestration. This application features intelligent query rewriting, document processing, and web search fallback capabilities to provide comprehensive AI-power
- [Hybrid Search Rag](rag_tutorials/hybrid_search_rag/main.py) — A powerful document Q&A application that leverages Hybrid Search (RAG) and Claude's advanced language capabilities to provide comprehensive answers. Built with RAGLite for robust document processing and retrieval, and Streamlit for an intuitive chat interface, this system seamlessly combines documen
- [Knowledge Graph Rag Citations](rag_tutorials/knowledge_graph_rag_citations/knowledge_graph_rag.py) — A Streamlit application demonstrating how **Knowledge Graph-based Retrieval-Augmented Generation (RAG)** provides multi-hop reasoning with fully verifiable source attribution.
- [Llama3.1 Local Rag](rag_tutorials/llama3.1_local_rag/llama3.1_local_rag.py) — Streamlit app that allows you to chat with any webpage using local Llama-3.1 and Retrieval Augmented Generation (RAG). This app runs entirely on your computer, making it 100% free and without the need for an internet connection.
- [Local Hybrid Search Rag](rag_tutorials/local_hybrid_search_rag/local_main.py) — A powerful document Q&A application that leverages Hybrid Search (RAG) and local LLMs for comprehensive answers. Built with RAGLite for robust document processing and retrieval, and Streamlit for an intuitive chat interface, this system combines document-specific knowledge with local LLM capabilitie
- [Local Rag Agent](rag_tutorials/local_rag_agent/local_rag_agent.py) — RAG (Retrieval Augmented Generation) project: local_rag_agent
- [Qwen Local Rag](rag_tutorials/qwen_local_rag/qwen_local_rag_agent.py) — This RAG Application demonstrates how to build a powerful Retrieval-Augmented Generation (RAG) system using locally running Qwen 3 and Gemma 3 models via Ollama. It combines document processing, vector search, and web search capabilities to provide accurate, context-aware responses to user queries. 
- [Rag](rag_tutorials/agentic_rag_math_agent/rag/guardrails.py) — RAG (Retrieval Augmented Generation) project: rag
- [Rag Agent Cohere](rag_tutorials/rag_agent_cohere/rag_agent_cohere.py) — A RAG Agentic system built with Cohere's new model Command-r7b-12-2024, Qdrant for vector storage, Langchain for RAG and LangGraph for orchestration. This application allows users to upload documents, ask questions about them, and get AI-powered responses with fallback to web search when needed.
- [Rag As A Service](rag_tutorials/rag-as-a-service/rag_app.py) — Build and deploy a production-ready Retrieval-Augmented Generation (RAG) service using Claude Sonnet 5.5 and Ragie.ai. This implementation allows you to create a document querying system with a user-friendly Streamlit interface in less than 50 lines of Python code.
- [Rag Chain](rag_tutorials/rag_chain/app.py) — RAG (Retrieval Augmented Generation) project: rag_chain
- [Rag Database Routing](rag_tutorials/rag_database_routing/rag_database_routing.py) — RAG (Retrieval Augmented Generation) project: rag_database_routing
- [Rag Failure Diagnostics Clinic](rag_tutorials/rag_failure_diagnostics_clinic/rag_failure_diagnostics_clinic.py) — A small, framework-agnostic **RAG failure diagnostics clinic**.
- [Vision Rag](rag_tutorials/vision_rag/vision_rag.py) — A powerful visual Retrieval-Augmented Generation (RAG) system that utilizes Cohere's state-of-the-art Embed-4 model for multimodal embedding and Google's efficient Gemini 2.5 Flash model for answering questions about images and PDF pages.

</details>

<details>
<summary><strong>🚀 Advanced AI Agents</strong> — 25 apps</summary>

- [Ai 3Dpygame R1](advanced_ai_agents/autonomous_game_playing_agent_apps/ai_3dpygame_r1/ai_3dpygame_r1.py) — Advanced AI Agents project: ai_3dpygame_r1
- [Ai Agent Governance](advanced_ai_agents/single_agent_apps/ai_agent_governance/ai_agent_governance.py) — Learn how to build a governance layer that enforces deterministic policies on AI agents, preventing dangerous actions before they execute.
- [Ai Chess Agent](advanced_ai_agents/autonomous_game_playing_agent_apps/ai_chess_agent/ai_chess_agent.py) — Advanced AI Agents project: ai_chess_agent
- [Ai Consultant Agent](advanced_ai_agents/single_agent_apps/ai_consultant_agent/agent.py) — Advanced AI Agents project: ai_consultant_agent
- [Ai Customer Support Agent](advanced_ai_agents/single_agent_apps/ai_customer_support_agent/customer_support_agent.py) — Advanced AI Agents project: ai_customer_support_agent
- [Ai Deep Research Agent](advanced_ai_agents/single_agent_apps/ai_deep_research_agent/deep_research_openai.py) — Advanced AI Agents project: ai_deep_research_agent
- [Ai Email Gtm Reachout Agent](advanced_ai_agents/single_agent_apps/ai_email_gtm_reachout_agent/ai_email_gtm_reachout.py) — Advanced AI Agents project: ai_email_gtm_reachout_agent
- [Ai Fraud Investigation Agent](advanced_ai_agents/single_agent_apps/ai_fraud_investigation_agent/fraud_investigation_agent.py) — An AI-powered autonomous fraud investigation agent that cross-references childcare provider licensing records against physical building data to detect anomalies. The agent uses public data — Cook County property records, Illinois DCFS licensing, Google Maps, and the Secretary of State — to find faci
- [Ai Health Fitness Agent](advanced_ai_agents/single_agent_apps/ai_health_fitness_agent/health_agent.py) — Advanced AI Agents project: ai_health_fitness_agent
- [Ai Investment Agent](advanced_ai_agents/single_agent_apps/ai_investment_agent/investment_agent.py) — Advanced AI Agents project: ai_investment_agent
- [Ai Journalist Agent](advanced_ai_agents/single_agent_apps/ai_journalist_agent/journalist_agent.py) — This Streamlit app is an AI-powered journalist agent that generates high-quality articles using OpenAI GPT-4o. It automates the process of researching, writing, and editing articles, allowing you to create compelling content on any topic with ease.
- [Ai Meeting Agent](advanced_ai_agents/single_agent_apps/ai_meeting_agent/meeting_agent.py) — Advanced AI Agents project: ai_meeting_agent
- [Ai Movie Production Agent](advanced_ai_agents/single_agent_apps/ai_movie_production_agent/movie_production_agent.py) — Advanced AI Agents project: ai_movie_production_agent
- [Ai Personal Finance Agent](advanced_ai_agents/single_agent_apps/ai_personal_finance_agent/finance_agent.py) — This Streamlit app is an AI-powered personal finance planner that generates personalized financial plans using OpenAI GPT-4o. It automates the process of researching, planning, and creating tailored budgets, investment strategies, and savings goals, empowering you to take control of your financial f
- [Ai Recipe Meal Planning Agent](advanced_ai_agents/single_agent_apps/ai_recipe_meal_planning_agent/ai_recipe_meal_planning_agent.py) — An intelligent meal planning agent built with Agno that helps you discover recipes, analyze nutrition, estimate costs, and create weekly meal plans based on your ingredients and dietary preferences.
- [Ai Startup Insight Fire1 Agent](advanced_ai_agents/single_agent_apps/ai_startup_insight_fire1_agent/ai_startup_insight_fire1_agent.py) — An advanced web extraction and analysis tool built using Firecrawl's FIRE-1 agent + extract v1 endpoint and the Agno Agent framework to get details of a new startup instantly! This application automatically extracts structured data from startup websites and provides AI-powered business analysis, mak
- [Ai System Architect R1](advanced_ai_agents/single_agent_apps/ai_system_architect_r1/ai_system_architect_r1.py) — An Agno agentic system that provides expert software architecture analysis and recommendations using a dual-model approach combining DeepSeek R1's Reasoning and Claude. The system provides detailed technical analysis, implementation roadmaps, and architectural decisions for complex software systems.
- [Ai Tic Tac Toe Agent](advanced_ai_agents/autonomous_game_playing_agent_apps/ai_tic_tac_toe_agent/app.py) — An interactive Tic-Tac-Toe game where two AI agents powered by different language models compete against each other built on Agno Agent Framework and Streamlit as UI.
- [Desktop](advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/windows_use/desktop/config.py) — Advanced AI Agents project: desktop
- [Live Demo](advanced_ai_agents/single_agent_apps/earnings_call_analyst_agent/live_demo/server.py) — Advanced AI Agents project: live_demo
- [Prompt](advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/windows_use/agent/prompt/service.py) — Advanced AI Agents project: prompt
- [Registry](advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/windows_use/agent/registry/service.py) — Advanced AI Agents project: registry
- [Research Agent Gemini Interaction Api](advanced_ai_agents/single_agent_apps/research_agent_gemini_interaction_api/research_planner_executor_agent.py) — A streamlined multi-phase research agent built with **Google's Interactions API** that demonstrates stateful conversations, model mixing, background execution, and automatic infographic generation.
- [Tools](advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/windows_use/agent/tools/service.py) — Advanced AI Agents project: tools
- [Tree](advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/windows_use/tree/config.py) — Advanced AI Agents project: tree

</details>

<details>
<summary><strong>🌱 Starter AI Agents</strong> — 17 apps</summary>

- [Ai Blog To Podcast Agent](starter_ai_agents/ai_blog_to_podcast_agent/blog_to_podcast_agent.py) — This is a Streamlit-based application that allows users to convert any blog post into a podcast. The app uses OpenAI's GPT-4 model for summarization, Firecrawl for scraping blog content, and ElevenLabs API for generating audio. Users simply input a blog URL, and the app will generate a podcast episo
- [Ai Breakup Recovery Agent](starter_ai_agents/ai_breakup_recovery_agent/ai_breakup_recovery_agent.py) — Starter AI Agents project: ai_breakup_recovery_agent
- [Ai Data Analysis Agent](starter_ai_agents/ai_data_analysis_agent/ai_data_analyst.py) — Starter AI Agents project: ai_data_analysis_agent
- [Ai Data Visualisation Agent](starter_ai_agents/ai_data_visualisation_agent/ai_data_visualisation_agent.py) — Starter AI Agents project: ai_data_visualisation_agent
- [Ai Life Insurance Advisor Agent](starter_ai_agents/ai_life_insurance_advisor_agent/life_insurance_advisor_agent.py) — A Streamlit application that helps users estimate the amount of term life insurance they may need and surfaces currently available policy options. The app is powered by the **Agno** agent framework, uses **OpenAI GPT-5** as the LLM, the **E2B** sandbox for deterministic coverage calculations, and **
- [Ai Medical Imaging Agent](starter_ai_agents/ai_medical_imaging_agent/ai_medical_imaging.py) — A Medical Imaging Diagnosis Agent build on agno powered by Gemini 2.0 Flash that provides AI-assisted analysis of medical images of various scans. The agent acts as a medical imaging diagnosis expert to analyze various types of medical images and videos, providing detailed diagnostic insights and ex
- [Ai Meme Generator Agent Browseruse](starter_ai_agents/ai_meme_generator_agent_browseruse/ai_meme_generator_agent.py) — The AI Meme Generator Agent is a powerful browser automation tool that creates memes using AI agents. This app combines multi-LLM capabilities with automated browser interactions to generate memes based on text prompts through direct website manipulation.
- [Ai Music Generator Agent](starter_ai_agents/ai_music_generator_agent/music_generator_agent.py) — This is a Streamlit-based application that allows users to generate music using the ModelsLab API and OpenAI's GPT-4 model. Users can input a prompt describing the type of music they want to generate, and the application will generate a music track in MP3 format based on the given prompt.
- [Ai Reasoning Agent](starter_ai_agents/ai_reasoning_agent/local_ai_reasoning_agent.py) — The AI Reasoning Agent leverages advanced AI models to provide insightful reasoning and decision-making capabilities. This agent is designed to assist users in various analytical tasks by processing information and generating structured outputs.
- [Ai Startup Trend Analysis Agent](starter_ai_agents/ai_startup_trend_analysis_agent/startup_trends_agent.py) — Starter AI Agents project: ai_startup_trend_analysis_agent
- [Ai Travel Agent](starter_ai_agents/ai_travel_agent/local_travel_agent.py) — Starter AI Agents project: ai_travel_agent
- [Ai X402 Paying Agent](starter_ai_agents/ai_x402_paying_agent/seller.py) — An AI agent with its own crypto wallet that **pays for the data it needs** — no API keys, no subscriptions, no signup.
- [Mixture Of Agents](starter_ai_agents/mixture_of_agents/mixture-of-agents.py) — Starter AI Agents project: mixture_of_agents
- [Multimodal Ai Agent](starter_ai_agents/multimodal_ai_agent/multimodal_agent.py) — A Streamlit application that combines video analysis and web search capabilities using Google's Gemini 2.5 model. This agent can analyze uploaded videos and answer questions by combining visual understanding with web-search.
- [Openai Research Agent](starter_ai_agents/openai_research_agent/research_agent.py) — A multi-agent research application built with OpenAI's Agents SDK and Streamlit. This application enables users to conduct comprehensive research on any topic by leveraging multiple specialized AI agents.
- [Web Scraping Ai Agent](starter_ai_agents/web_scraping_ai_agent/ai_scrapper.py) — Starter AI Agents project: web_scraping_ai_agent
- [Xai Finance Agent](starter_ai_agents/xai_finance_agent/xai_finance_agent.py) — This application creates a financial analysis agent powered by xAI's Grok model, combining real-time stock data with web search capabilities. It provides structured financial insights through an interactive playground interface.

</details>

<details>
<summary><strong>🎨 Generative UI and Agentic Frontends</strong> — 13 apps</summary>

- [Agent](generative_ui_agents/ai-dashboard-canvas-agent/agent/agent.py) — Generative UI and Agentic Frontends project: agent
- [Agent](generative_ui_agents/ai-deep-research-agent/agent/main.py) — Generative UI and Agentic Frontends project: agent
- [Agent](generative_ui_agents/ai-financial-coach-agent/agent/main.py) — Generative UI and Agentic Frontends project: agent
- [Evals](generative_ui_agents/ai-mcp-app-builder/apps/mcp-use-server/.agent/skills/chatgpt-app-builder/evals) — Manual evaluations for the chatgpt-app-builder skill.
- [Evals](generative_ui_agents/ai-mcp-app-builder/apps/mcp-use-server/.agent/skills/mcp-builder/evals) — Manual evaluations for the mcp-builder skill.
- [Mcp Server](generative_ui_agents/mcp-apps-generative-ui-showcase/mcp-server/package.json) — Generative UI and Agentic Frontends project: mcp-server
- [Runtime](generative_ui_agents/ai-shadcn-component-generator/apps/runtime/package.json) — Generative UI and Agentic Frontends project: runtime
- [Schemas](generative_ui_agents/generative-ui-starter-project/agent/src/a2ui/schemas/__init__.py) — Generative UI and Agentic Frontends project: schemas
- [Src](generative_ui_agents/ai-knowledge-explorer/agent/src/state.py) — Generative UI and Agentic Frontends project: src
- [Src](generative_ui_agents/ai-shadcn-component-generator/apps/agent/src/bounded_memory_saver.py) — Generative UI and Agentic Frontends project: src
- [Threejs Server](generative_ui_agents/ai-mcp-app-builder/apps/threejs-server/package.json) — Interactive 3D scene renderer using Three.js. Demonstrates streaming code preview and full MCP App integration.
- [Ui](generative_ui_agents/ai-shadcn-component-generator/apps/ui/package.json) — Generative UI and Agentic Frontends project: ui
- [Web](generative_ui_agents/ai-mcp-app-builder/apps/web/package.json) — Generative UI and Agentic Frontends project: web

</details>

<details>
<summary><strong>🧰 Standalone Apps & Tools</strong> — 12 apps</summary>

- [Backend](advanced_llm_apps/multimodal_video_moment_finder/backend/server.py) — Standalone Apps & Tools project: backend
- [Frontend](advanced_llm_apps/multimodal_video_moment_finder/frontend/package.json) — This is a [Next.js](https://nextjs.org) project bootstrapped with [`create-next-app`](https://nextjs.org/docs/app/api-reference/cli/create-next-app).
- [Gpt Oss Critique Improvement Loop](advanced_llm_apps/gpt_oss_critique_improvement_loop/streamlit_app.py) — A Streamlit app demonstrating the "Automatic Critique + Improvement Loop" pattern using GPT-OSS via Groq.
- [Helpers](advanced_llm_apps/chat-with-tarots/helpers/help_func.py) — Standalone Apps & Tools project: helpers
- [Llm Router App](advanced_llm_apps/cursor_ai_experiments/llm_router_app/llm_router.py) — This Streamlit application demonstrates the use of RouteLLM, a system that intelligently routes queries between different language models based on the complexity of the task. It provides a chat interface where users can interact with AI models, and the app automatically selects the most appropriate 
- [Local Chatgpt Clone](advanced_llm_apps/cursor_ai_experiments/local_chatgpt_clone/chatgpt_clone_llama3.py) — This project demonstrates how to build a ChatGPT clone using the Llama-3 model running locally on your computer. The application is built using Python and Streamlit, providing a user-friendly interface for interacting with the language model. Best of all, it's 100% free and doesn't require an intern
- [Mcp App](advanced_llm_apps/excaliflow/mcp-app/package.json) — Standalone Apps & Tools project: mcp-app
- [Needle](advanced_llm_apps/needle/package.json) — **A new way to find.** Find what you mean, not just what matches. Describe what you are looking for in your own words, without knowing the words the page uses. Needle finds relevant passages and highlights the sentence that matters, right in the original text. Use it on webpages with the Chrome exte
- [Resume Job Matcher](advanced_llm_apps/resume_job_matcher/app.py) — Standalone Apps & Tools project: resume_job_matcher
- [Ripple](advanced_llm_apps/ripple/package.json) — **Change one thing and find everything else that needs to change, with suggested fixes.** Ripple catches related inconsistencies as you edit, right inside your Google Doc. Change a date, a plan, or a requirement, and see which other sentences need attention. Fast, near real-time checks highlight aff
- [Take Back Your Tv](advanced_llm_apps/take-back-your-tv) — **One file that gets a coding agent to clean up your smart TV.** Give [`agent.md`](advanced_llm_apps/take-back-your-tv/agent.md) to Claude
- [Thinkpath Chatbot App](advanced_llm_apps/thinkpath_chatbot_app/package.json) — *Strategic Thinking Assistant with Local LLM Integration*

</details>

<details>
<summary><strong>🛠️ Agent Skills</strong> — 9 apps</summary>

- [Advisor Orchestrator Worker](agent_skills/advisor-orchestrator-worker) — **One model is a bottleneck. A team with one brain, twenty hands, and a board advisor is not.**
- [Backend](agent_skills/self-improving-agent-skills/backend/app.py) — Agent Skills project: backend
- [Frontend](agent_skills/self-improving-agent-skills/frontend/package.json) — Agent Skills project: frontend
- [Scripts](agent_skills/commit-archaeologist/scripts/archaeologist.py) — Agent Skills project: scripts
- [Scripts](agent_skills/dependency-doctor/scripts/dep_doctor.py) — Agent Skills project: scripts
- [Scripts](agent_skills/first-reader/scripts/ask.py) — Agent Skills project: scripts
- [Scripts](agent_skills/project-graveyard/scripts/graveyard.py) — Agent Skills project: scripts
- [Scripts](agent_skills/scope-creep-detector/scripts/scope_creep.py) — Agent Skills project: scripts
- [Thinking Out Loud](agent_skills/thinking-out-loud) — Ramble at your agent by voice. Audit what it heard before it acts.

</details>

<details>
<summary><strong>🔌 MCP AI Agents</strong> — 8 apps</summary>

- [Ai Travel Planner Mcp Agent Team](mcp_ai_agents/ai_travel_planner_mcp_agent_team/app.py) — A sophisticated Streamlit-based AI travel planning application that creates extremely detailed, personalized travel itineraries using multiple MCP servers and Google Maps integration. The app uses Airbnb MCP for real accommodation data and a custom Google Maps MCP for precise distance calculations a
- [Browser Mcp Agent](mcp_ai_agents/browser_mcp_agent/main.py) — https://github.com/user-attachments/assets/a01e09fa-131b-479a-8df3-2d1a61fd80f3
- [Dependency Upgrade Advisor](mcp_ai_agents/dependency_upgrade_advisor/dependency_upgrade_advisor.py) — A Streamlit app that tells you what an upgrade will break before you run it. Paste a `requirements.txt` or `package.json`, tick the packages you want to upgrade, and get a short report per package: what changes between your version and the target, what to change in your code, and how to check it.
- [Github Mcp Agent](mcp_ai_agents/github_mcp_agent/github_agent.py) — MCP AI Agents project: github_mcp_agent
- [Multi Mcp Agent](mcp_ai_agents/multi_mcp_agent/multi_mcp_agent.py) — The Multi-MCP Intelligent Assistant is a powerful productivity tool that integrates multiple Model Context Protocol (MCP) servers to provide seamless access to GitHub, Perplexity, Calendar, and Gmail services through natural language interactions. This advanced AI assistant is powered by Agno's AI A
- [Multi Mcp Agent Router](mcp_ai_agents/multi_mcp_agent_router/agent_forge.py) — A Streamlit app that demonstrates the **multi-agent + MCP** pattern: specialized AI agents that each connect to different MCP servers to handle domain-specific tasks.
- [Notion Mcp Agent](mcp_ai_agents/notion_mcp_agent/notion_mcp_agent.py) — MCP AI Agents project: notion_mcp_agent
- [Openai Remote Mcp Bridge](mcp_ai_agents/openai_remote_mcp_bridge/openai_remote_mcp_bridge.py) — Learn how to connect a plain OpenAI function-calling loop to a hosted Streamable HTTP MCP server—without an agent framework.

</details>

<details>
<summary><strong>💬 Chat with X</strong> — 7 apps</summary>

- [Chat With Github](advanced_llm_apps/chat_with_X_tutorials/chat_with_github/chat_github.py) — LLM app with RAG to chat with GitHub Repo in just 30 lines of Python Code. The app uses Retrieval Augmented Generation (RAG) to provide accurate answers to questions based on the content of the specified GitHub repository.
- [Chat With Gmail](advanced_llm_apps/chat_with_X_tutorials/chat_with_gmail/chat_gmail.py) — Chat with X project: chat_with_gmail
- [Chat With Pdf](advanced_llm_apps/chat_with_X_tutorials/chat_with_pdf/chat_pdf.py) — Chat with X project: chat_with_pdf
- [Chat With Research Papers](advanced_llm_apps/chat_with_X_tutorials/chat_with_research_papers/chat_arxiv.py) — This Streamlit app enables you to engage in interactive conversations with arXiv, a vast repository of scholarly articles, using GPT-4o. With this RAG application, you can easily access and explore the wealth of knowledge contained within arXiv.
- [Chat With Substack](advanced_llm_apps/chat_with_X_tutorials/chat_with_substack/chat_substack.py) — Streamlit app that allows you to chat with a Substack newsletter using OpenAI's API and the Embedchain library. This app leverages GPT-4 to provide accurate answers to questions based on the content of the specified Substack newsletter.
- [Chat With Youtube Videos](advanced_llm_apps/chat_with_X_tutorials/chat_with_youtube_videos/chat_youtube.py) — Chat with X project: chat_with_youtube_videos
- [Streaming Ai Chatbot](advanced_llm_apps/chat_with_X_tutorials/streaming_ai_chatbot/package.json) — A minimal example demonstrating **real-time AI streaming** and **conversation state management** using the Motia framework.

</details>

<details>
<summary><strong>🧠 LLM Apps with Memory</strong> — 7 apps</summary>

- [Adk Career Coach Agent Memory](advanced_llm_apps/llm_apps_with_memory_tutorials/adk_career_coach_agent_memory/adk_career_coach_agent_memory.py) — This Streamlit app implements a multi-agent career coaching assistant built with Google's Agent Development Kit (ADK). A **career orchestrator agent** delegates each question to the right **specialist sub-agent** (resume, interview practice, skills/learning roadmap, or salary), while **Mem0 + Qdrant
- [Ai Arxiv Agent Memory](advanced_llm_apps/llm_apps_with_memory_tutorials/ai_arxiv_agent_memory/ai_arxiv_agent_memory.py) — LLM Apps with Memory project: ai_arxiv_agent_memory
- [Ai Travel Agent Memory](advanced_llm_apps/llm_apps_with_memory_tutorials/ai_travel_agent_memory/travel_agent_memory.py) — This Streamlit app implements an AI-powered travel assistant that remembers user preferences and past interactions. It utilizes OpenAI's GPT-4o for generating responses and Mem0 with Qdrant for maintaining conversation history.
- [Llama3 Stateful Chat](advanced_llm_apps/llm_apps_with_memory_tutorials/llama3_stateful_chat/local_llama3_chat.py) — LLM Apps with Memory project: llama3_stateful_chat
- [Llm App Personalized Memory](advanced_llm_apps/llm_apps_with_memory_tutorials/llm_app_personalized_memory/llm_app_memory.py) — This Streamlit app is an AI-powered chatbot that uses OpenAI's GPT-4o model with a persistent memory feature. It allows users to have conversations with the AI while maintaining context across multiple interactions.
- [Local Chatgpt With Memory](advanced_llm_apps/llm_apps_with_memory_tutorials/local_chatgpt_with_memory/local_chatgpt_memory.py) — This Streamlit application implements a fully local ChatGPT-like experience using Llama 3.1, featuring personalized memory storage for each user. All components, including the language model, embeddings, and vector store, run locally without requiring external API keys.
- [Multi Llm Memory](advanced_llm_apps/llm_apps_with_memory_tutorials/multi_llm_memory/multi_llm_memory.py) — This Streamlit application demonstrates a multi-LLM system with a shared memory layer, allowing users to interact with different language models while maintaining conversation history and context across sessions.

</details>

<details>
<summary><strong>🎙️ Voice AI Agents</strong> — 4 apps</summary>

- [Ai Audio Tour Agent](voice_ai_agents/ai_audio_tour_agent/agent.py) — Voice AI Agents project: ai_audio_tour_agent
- [Customer Support Voice Agent](voice_ai_agents/customer_support_voice_agent/customer_support_voice_agent.py) — Voice AI Agents project: customer_support_voice_agent
- [Live Demo](voice_ai_agents/insurance_claim_live_agent_team/live_demo/server.py) — Voice AI Agents project: live_demo
- [Voice Rag Openaisdk](voice_ai_agents/voice_rag_openaisdk/rag_voice.py) — Voice AI Agents project: voice_rag_openaisdk

</details>

<details>
<summary><strong>⏰ Always-on Agents</strong> — 2 apps</summary>

- [Always On Hn Briefing Agent](always_on_agents/always_on_hn_briefing_agent/agent.py) — AgentScout is an always-on Hacker News briefing agent built with Google ADK. It scans Hacker News for high-signal stories about AI agents, MCP, coding agents, workflow automation, and LLM apps, then turns the best links into a concise engineering brief.
- [Release Radar Agent](always_on_agents/release_radar_agent/agent.py) — Release Radar is an always-on dependency briefing agent built with Google ADK. It reads `requirements.txt` or `package.json`, checks mapped dependencies against GitHub releases, and reports only changes that need attention: breaking changes, deprecations, security fixes, yanked releases, and major-v

</details>

<details>
<summary><strong>🎯 LLM Fine-tuning</strong> — 2 apps</summary>

- [Gemma3 Finetuning](advanced_llm_apps/llm_finetuning_tutorials/gemma3_finetuning/finetune_gemma3.py) — Minimal example to finetune Google's Gemma 3 Instruct models with Unsloth using 4-bit loading + LoRA. Small, readable, and runnable on a CUDA GPU.
- [Llama3.2 Finetuning](advanced_llm_apps/llm_finetuning_tutorials/llama3.2_finetuning/finetune_llama3.2.py) — LLM Fine-tuning project: llama3.2_finetuning

</details>

<details>
<summary><strong>⚡ LLM Optimization Tools</strong> — 2 apps</summary>

- [Headroom Context Optimization](advanced_llm_apps/llm_optimization_tools/headroom_context_optimization/headroom_demo.py) — Reduce LLM API costs by 50-90% through intelligent context compression. Tool outputs are 70-95% redundant boilerplate—Headroom compresses that away while preserving accuracy.
- [Toonify Token Optimization](advanced_llm_apps/llm_optimization_tools/toonify_token_optimization/quick_test.py) — Reduce LLM API costs by 30-60% using TOON (Token-Oriented Object Notation) format for structured data serialization.

</details>

> 💡 Every entry links straight to its source (entry file when present, app folder otherwise).
> Explore interactively: `python navigator.py`

<!-- CATALOG:END -->
