"""Run ALL 8 MCP AI Agents apps in the pinned .venv-mcp environment.

Usage:
    python mcp_run_all_venv.py            # launch all, health-check, stop
    python mcp_run_all_venv.py --keep     # launch all and KEEP them running (Ctrl+C to stop)

Each app is a Streamlit UI. Without API keys the UI loads fine, but agent
actions need keys. Put them in a `.env` file next to this script
(copy `.env.example` -> `.env`):
    OPENAI_API_KEY (all apps)  +  OPENAI_BASE_URL / OPENAI_MODEL for Gemini
    GITHUB_TOKEN (github), NOTION_API_KEY (notion), GOOGLE_MAPS_API_KEY (travel)
"""
import subprocess
import time
import urllib.request
import sys
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
VENV_PY = os.path.join(ROOT, ".venv-mcp", "Scripts", "python.exe")
if not os.path.exists(VENV_PY):
    print("ERROR: .venv-mcp not found. Create it first:")
    print('  python -m venv .venv-mcp')
    sys.exit(1)


def load_dotenv():
    """Load KEY=VALUE pairs from ./.env into the environment (if present).

    Minimal, dependency-free loader: one KEY=VALUE per non-comment line.
    Existing environment variables take precedence.
    """
    path = os.path.join(ROOT, ".env")
    if not os.path.exists(path):
        print(f"[env] no .env file found at {path} — using current environment only")
        return
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            key, value = key.strip(), value.strip().strip('"').strip("'")
            if key:
                os.environ.setdefault(key, value)
    print(f"[env] loaded .env from {path}")
    print(f"[env] OPENAI_BASE_URL={os.environ.get('OPENAI_BASE_URL') or '(OpenAI default)'}")
    print(f"[env] OPENAI_MODEL={os.environ.get('OPENAI_MODEL') or '(default per app)'}")
    print(f"[env] key set: OPENAI_API_KEY={'yes' if os.environ.get('OPENAI_API_KEY') else 'NO'}")

APPS = [
    (8501, "github_mcp_agent",                    "mcp_ai_agents/github_mcp_agent/github_agent.py"),
    (8502, "multi_mcp_agent",                     "mcp_ai_agents/multi_mcp_agent/multi_mcp_agent.py"),
    (8503, "dependency_upgrade_advisor",          "mcp_ai_agents/dependency_upgrade_advisor/dependency_upgrade_advisor.py"),
    (8504, "notion_mcp_agent",                    "mcp_ai_agents/notion_mcp_agent/notion_mcp_agent.py"),
    (8505, "openai_remote_mcp_bridge",            "mcp_ai_agents/openai_remote_mcp_bridge/openai_remote_mcp_bridge.py"),
    (8506, "multi_mcp_agent_router",              "mcp_ai_agents/multi_mcp_agent_router/agent_forge.py"),
    (8507, "ai_travel_planner_mcp_agent_team",    "mcp_ai_agents/ai_travel_planner_mcp_agent_team/app.py"),
    (8508, "browser_mcp_agent",                   "mcp_ai_agents/browser_mcp_agent/main.py"),
]

def main():
    keep = "--keep" in sys.argv
    load_dotenv()
    print("=" * 70)
    print(f"LAUNCHING {len(APPS)} MCP APPS (venv: .venv-mcp)")
    print("=" * 70)

    procs = []
    for port, name, script in APPS:
        logf = open(f"_mcp_{port}.log", "w", encoding="utf-8")
        p = subprocess.Popen(
            [VENV_PY, "-m", "streamlit", "run", script,
             "--server.port", str(port),
             "--server.address", "127.0.0.1",
             "--server.headless", "true",
             "--browser.gatherUsageStats", "false"],
            stdout=logf, stderr=subprocess.STDOUT, cwd=os.path.dirname(os.path.abspath(__file__)),
        )
        procs.append((port, name, p, logf))
        print(f"  [LAUNCHED] {name:36s} -> http://127.0.0.1:{port}  (pid {p.pid})")

    time.sleep(25)

    print("\n" + "=" * 70)
    print("HEALTH CHECK")
    print("=" * 70)
    results = []
    for port, name, p, logf in procs:
        url = f"http://127.0.0.1:{port}/"
        status = "UNKNOWN"
        for _ in range(12):
            try:
                with urllib.request.urlopen(url, timeout=5) as r:
                    status = r.status
                    break
            except Exception:
                time.sleep(4)
        alive = p.poll() is None
        ok = status == 200 and alive
        print(f"  [{'UP  ' if ok else 'DOWN'}] {name:36s} :{port}  http={status}")
        results.append((port, name, p, logf, ok))

    up = sum(1 for r in results if r[4])
    print(f"\nSUMMARY: {up}/{len(results)} apps serving")

    if keep:
        print("\n[KEEP] All apps left running. Open in browser:")
        for port, name, p, logf, ok in results:
            print(f"  http://127.0.0.1:{port}  ({name})")
        print("\nPress Ctrl+C to stop everything.")
        try:
            while True:
                time.sleep(5)
        except KeyboardInterrupt:
            pass
    else:
        print("\nStopping all apps (logs: _mcp_<port>.log)...")

    for port, name, p, logf, ok in results:
        if p.poll() is None:
            try:
                p.terminate()
            except Exception:
                pass
        logf.close()
    time.sleep(2)
    for port, name, p, logf, ok in results:
        if p.poll() is None:
            try:
                p.kill()
            except Exception:
                pass
    print("Done.")

if __name__ == "__main__":
    main()
