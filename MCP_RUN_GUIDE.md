# How to Run the MCP AI Agents (8 apps)

All 8 apps are Streamlit UIs. They load without API keys, but agent **actions** need keys.

## One-time setup (pinned environment)

```powershell
cd "C:\Computer Science & Engineering\LLM\awesome-llm-apps"
python -m venv .venv-mcp
.\.venv-mcp\Scripts\pip install "streamlit>=1.28.0" "agno==2.9.0" "mcp>=1.28.1,<2" "openai" "python-dotenv" "sqlalchemy" "mcp-agent>=0.0.14" "icalendar" "anthropic" "pydantic" "strands-agents[openai]" "google-search-results"
```

> Why `.venv-mcp`? The global environment has agno 3.3.0, which removed
> `MultiMCPTools` (used by the travel planner). The repo targets agno 2.x, so
> pinning `agno==2.9.0` in a dedicated venv keeps every app working together.

## Run all 8 at once

```powershell
python mcp_run_all_venv.py            # launch, health-check, stop
python mcp_run_all_venv.py --keep     # launch and keep running
```

| Port | App | Notes |
|------|-----|-------|
| 8501 | Github Mcp Agent | needs `GITHUB_TOKEN` (sidebar field) |
| 8502 | Multi Mcp Agent | multiple MCP servers in one UI |
| 8503 | Dependency Upgrade Advisor | no account needed (Context7/DeepWiki are public) |
| 8504 | Notion Mcp Agent | needs `NOTION_API_KEY` |
| 8505 | Openai Remote Mcp Bridge | OpenAI API <-> remote MCP bridge |
| 8506 | Multi Mcp Agent Router | routes prompts to the right MCP tool |
| 8507 | Ai Travel Planner Team | multi-agent: calendar + search + LLM |
| 8508 | Browser Mcp Agent | browser automation over MCP |

Every app uses `OPENAI_API_KEY` as the LLM brain — paste it in the sidebar
(input field) or set it in the environment before launching.

## Using a Gemini key instead of OpenAI

6 of the 8 apps speak the OpenAI wire protocol, so a **Gemini API key** works
with zero code changes — just point them at Google's OpenAI-compatible
endpoint via environment variables:

```powershell
copy .env.example .env
# then edit .env (kept local, never committed):
```

```ini
OPENAI_API_KEY=AIzaSy...your-gemini-key
OPENAI_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
OPENAI_MODEL=gemini-2.5-flash
```

Then `python mcp_run_all_venv.py` loads `.env` automatically (it prints
which base_url/model are active). OpenAI stays the default: leave
`OPENAI_BASE_URL` unset and nothing changes.

| App | Works with Gemini? |
|-----|--------------------|
| Github Mcp Agent, Multi Mcp Agent, Notion Mcp Agent, Dependency Upgrade Advisor, Openai Remote Mcp Bridge | ✅ via `OPENAI_BASE_URL` / `OPENAI_MODEL` |
| Browser Mcp Agent | ✅ via its `mcp_agent.config.yaml` `openai:` block: `base_url: https://generativelanguage.googleapis.com/v1beta/openai/` + `default_model: gemini-2.5-flash` + key in `mcp_agent.secrets.yaml` |
| Ai Travel Planner Team | ✅ LLM, but the Google Maps MCP step additionally wants `GOOGLE_MAPS_API_KEY` |
| Multi Mcp Agent Router | ❌ hardwired to Anthropic (`claude-sonnet-5-5`) — needs an Anthropic key |


## Run a single app

```powershell
.\.venv-mcp\Scripts\python.exe -m streamlit run mcp_ai_agents\github_mcp_agent\github_agent.py
```

## Tests

```powershell
.\.venv-mcp\Scripts\python.exe -m pytest mcp_ai_agents -v
```

- `openai_remote_mcp_bridge` tests: pass (26/26)
- `multi_mcp_agent_router` tests: need `mcp<2` (pinned in the venv)
- `ai_travel_planner` tests: need `agno 2.x` `MultiMCPTools` (pinned in the venv)
