# 🧪 LLM Excellence Lab

A fully organized, runnable collection of **238 LLM apps & agents** across **15 categories**, built on
[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) — plus an automated
demo suite, a pinned MCP environment, a Gemini-compatible LLM layer, and everything needed to go
from a fresh machine to running agents end-to-end.

```
CLONE → ORGANIZE (15 categories) → SETUP ENV → CONFIGURE KEYS (.env) → RUN DEMOS → TEST → LAUNCH MCP SUITE → VERIFY
```

---

## 🗺️ Workflow Diagram

```mermaid
flowchart TD
    A["1 · CLONE<br/>git clone this repo"] --> B["2 · ORGANIZE<br/>238 apps in 15 category folders<br/>app_index.json + APP_REGISTRY.md"]
    B --> C["3 · ENVIRONMENT<br/>Global Python 3.x<br/>.venv-mcp pinned venv<br/>Node + npx · Docker"]
    C --> D["4 · KEYS (.env)<br/>OPENAI_API_KEY or Gemini<br/>+ optional tool-service keys"]
    D --> E["5 · DEMO SUITE<br/>python run_all_demos.py<br/>7 scripted demos, 15 categories"]
    E --> F["6 · TESTS<br/>pytest mcp_ai_agents<br/>36 passed + 5 subtests"]
    F --> G["7 · MCP SUITE<br/>python mcp_run_all_venv.py --keep<br/>8 Streamlit apps, ports 8501–8508"]
    G --> H["8 · VERIFY<br/>HTTP 200 health check<br/>live agent query per app"]
    H --> I["9 · PUSH<br/>git add · commit · push"]
    I -.->|iterate| E

    D -.->|Gemini recipe| D2["OPENAI_BASE_URL=<br/>generativelanguage.googleapis.com<br/>/v1beta/openai/<br/>OPENAI_MODEL=gemini-2.5-flash"]
```

---

## 📁 Repository Layout

| Path | What it is |
|------|-----------|
| `agent_skills/` | Agent Skills (9 apps) |
| `standalone_apps_tools/` | Standalone Apps & Tools |
| `starter_ai_agents/` | Starter AI Agents |
| `advanced_ai_agents/` | Advanced AI Agents + Multi-agent Teams (largest area) |
| `always_on_agents/` | Always-on Agents |
| `generative_ui_agents/` | Generative UI & Agentic Frontends |
| `voice_ai_agents/` | Voice AI Agents |
| `mcp_ai_agents/` | MCP AI Agents (8 apps, the flagship suite) |
| `rag_tutorials/` | RAG (Retrieval Augmented Generation) |
| `advanced_llm_apps/` | LLM Apps with Memory · Chat with X · LLM Optimization · Fine-tuning |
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

## 🖼️ Showcase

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

## ⚙️ Setup (Procedure)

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

## ▶️ Run (Process)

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

## 📋 Protocol Summary (Do / Don't)

| ✅ Do | ❌ Don't |
|-------|----------|
| Keep all MCP work inside `.venv-mcp` | Run MCP apps from the global env (agno/mcp version drift) |
| Put keys in `.env` (git-ignored) or sidebar fields | Commit `.env`, tokens, or any `sk-`/`AIza`/`ghp_` string |
| Set `OPENAI_BASE_URL` **and** `OPENAI_MODEL` together for Gemini | Set only one (endpoint+model must agree) |
| Recreate `.venv-mcp` after a fresh clone | Commit `.venv-mcp/`, `__pycache__/`, `*.db`, logs |
| Run `run_all_demos.py` in a non-interactive shell | Expect interactive prompts in CI (demos fall back to scripted mode automatically) |

---

## 🔁 CI/Reproduction Script (one-liner per stage)

```bash
git clone <this-repo> && cd awesome-llm-apps
python -m venv .venv-mcp && .venv-mcp/bin/pip install "streamlit>=1.28" "agno==2.9.0" "mcp>=1.28.1,<2" openai python-dotenv sqlalchemy "mcp-agent>=0.0.14" icalendar anthropic pydantic "strands-agents[openai]" google-search-results
cp .env.example .env && $EDITOR .env                 # add your key (OpenAI or Gemini)
python run_all_demos.py                               # 7/7 SUCCESS
.venv-mcp/bin/python -m pytest mcp_ai_agents -q       # 36 + 5 subtests
python mcp_run_all_venv.py                            # 8/8 UP, HTTP 200
```

*(Windows: replace `.venv-mcp/bin/` with `.\.venv-mcp\Scripts\`.)*

---

## 📄 Provenance

Base app collection: [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)
(see its `LICENSE`). This lab adds: category organization, the demo suite, `.venv-mcp` pinning,
the Gemini-compatible `OPENAI_BASE_URL` layer, `.env` protocol, and this documentation.
