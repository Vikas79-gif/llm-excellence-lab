import subprocess, time, urllib.request, os, signal

APPS = [
    (8501, "github_mcp_agent", "mcp_ai_agents/github_mcp_agent/github_agent.py"),
    (8502, "multi_mcp_agent", "mcp_ai_agents/multi_mcp_agent/multi_mcp_agent.py"),
    (8503, "dependency_upgrade_advisor", "mcp_ai_agents/dependency_upgrade_advisor/dependency_upgrade_advisor.py"),
    (8504, "notion_mcp_agent", "mcp_ai_agents/notion_mcp_agent/notion_mcp_agent.py"),
    (8505, "openai_remote_mcp_bridge", "mcp_ai_agents/openai_remote_mcp_bridge/openai_remote_mcp_bridge.py"),
    (8506, "multi_mcp_agent_router", "mcp_ai_agents/multi_mcp_agent_router/agent_forge.py"),
    (8507, "ai_travel_planner_mcp_agent_team", "mcp_ai_agents/ai_travel_planner_mcp_agent_team/app.py"),
    (8508, "browser_mcp_agent", "mcp_ai_agents/browser_mcp_agent/main.py"),
]

procs = []
print(f"Launching {len(APPS)} Streamlit MCP apps...")
for port, name, script in APPS:
    logf = open(f"_mcp_{port}.log", "w", encoding="utf-8")
    p = subprocess.Popen(
        ["python", "-m", "streamlit", "run", script,
         "--server.port", str(port),
         "--server.address", "127.0.0.1",
         "--server.headless", "true",
         "--browser.gatherUsageStats", "false"],
        stdout=logf, stderr=subprocess.STDOUT, cwd="."
    )
    procs.append((port, name, p, logf))
    print(f"  [LAUNCHED] {name:38s} port {port} pid {p.pid}")

time.sleep(25)  # give streamlit time to boot

print("\n" + "=" * 70)
print("HEALTH CHECK (waiting for each app to serve HTTP 200)")
print("=" * 70)

results = []
for port, name, p, logf in procs:
    url = f"http://127.0.0.1:{port}/"
    status = "UNKNOWN"
    for attempt in range(12):
        try:
            with urllib.request.urlopen(url, timeout=5) as r:
                status = r.status
                break
        except Exception as e:
            time.sleep(4)
    alive = p.poll() is None
    print(f"  [{'UP' if status == 200 and alive else 'DOWN':4s}] {name:38s} :{port}  http={status}  process={'running' if alive else 'exited'}")
    results.append((port, name, p, logf, status, alive))

print("\n" + "=" * 70)
up = [r for r in results if r[4] == 200 and r[5]]
down = [r for r in results if not (r[4] == 200 and r[5])]
print(f"SUMMARY: {len(up)}/{len(results)} apps serving successfully")
print("=" * 70)

# Stop all processes (keep log files)
print("\nStopping all apps...")
for port, name, p, logf, status, alive in results:
    if alive:
        try:
            p.terminate()
        except Exception:
            pass
    logf.close()
time.sleep(2)
for port, name, p, logf, status, alive in results:
    if p.poll() is None:
        try:
            p.kill()
        except Exception:
            pass
print("All apps stopped. Logs saved to _mcp_<port>.log")
