import os, json, re

BASE = os.path.dirname(os.path.abspath(__file__))

def find_readme_description(readme):
    if not readme:
        return ""
    lines = readme.splitlines()
    seen_title = False
    for line in lines:
        s = line.strip()
        if s.startswith("#"):
            if seen_title:
                break
            seen_title = True
            continue
        if not s or s.startswith("!") or s.startswith("[") or s.startswith("|") or s.startswith(">"):
            continue
        return s[:300]
    return ""

def find_entry_point(root, files):
    candidates = [
        "main.py", "app.py", "run.py", "agent.py", "cli.py", "index.py",
        "streamlit_app.py", "server.py", "backend.py", "demo.py"
    ]
    for c in candidates:
        if c in files:
            return c
    pyfiles = [f for f in files if f.endswith(".py") and not f.startswith("test")]
    if pyfiles:
        return pyfiles[0]
    if "package.json" in files:
        return "package.json"
    return None

apps = []

for root, dirs, files in os.walk(BASE):
    rel = os.path.relpath(root, BASE)
    parts = rel.split(os.sep)

    # Skip top level or internal folders
    if rel == "." or parts[0] in (".git", ".github", "docs") or "node_modules" in parts or "__pycache__" in parts or "tests" in parts:
        continue

    # Determine standard 15 category classification
    cat = None
    subcat = None
    top = parts[0]

    if top == "agent_skills":
        if len(parts) >= 2 and parts[1] != "evals":
            cat = "Agent Skills"
    elif top == "starter_ai_agents":
        if len(parts) >= 2:
            cat = "Starter AI Agents"
    elif top == "always_on_agents":
        if len(parts) >= 2:
            cat = "Always-on Agents"
    elif top == "generative_ui_agents":
        if len(parts) >= 2:
            cat = "Generative UI and Agentic Frontends"
    elif top == "voice_ai_agents":
        if len(parts) >= 2:
            cat = "Voice AI Agents"
    elif top == "mcp_ai_agents":
        if len(parts) >= 2:
            cat = "MCP AI Agents"
    elif top == "rag_tutorials":
        if len(parts) >= 2:
            cat = "RAG (Retrieval Augmented Generation)"
    elif top == "ai_agent_framework_crash_course":
        if len(parts) >= 3: # e.g. google_adk_crash_course/1_starter_agent
            cat = "AI Agent Framework Crash Courses"
        elif len(parts) == 2:
            cat = "AI Agent Framework Crash Courses"
    elif top == "advanced_ai_agents":
        if len(parts) >= 2:
            sub = parts[1]
            if sub == "multi_agent_apps":
                cat = "Multi-agent Teams"
            elif sub == "single_agent_apps":
                cat = "Advanced AI Agents"
            elif sub == "autonomous_game_playing_agent_apps":
                cat = "Advanced AI Agents"
    elif top == "advanced_llm_apps":
        if len(parts) >= 2:
            sub = parts[1]
            if sub == "chat_with_X_tutorials":
                cat = "Chat with X"
            elif sub == "llm_apps_with_memory_tutorials":
                cat = "LLM Apps with Memory"
            elif sub == "llm_optimization_tools":
                cat = "LLM Optimization Tools"
            elif sub == "llm_finetuning_tutorials":
                cat = "LLM Fine-tuning"
            else:
                cat = "Standalone Apps & Tools"

    if not cat:
        continue

    # We want to identify distinct project directories (directories containing code or readme or requirements)
    has_readme = "README.md" in files
    has_py = any(f.endswith(".py") for f in files)
    has_pkg = "package.json" in files
    has_req = "requirements.txt" in files or "pyproject.toml" in files

    if not (has_readme or has_py or has_pkg or has_req):
        continue

    # Avoid capturing sub-sub directories of a project as duplicate apps unless they are separate client/backend/evals
    # e.g., if parent directory is already captured or if this is just a subfolder without code
    app_name = parts[-1]

    # Readme processing
    readme_text = ""
    if has_readme:
        try:
            with open(os.path.join(root, "README.md"), "r", encoding="utf-8") as f:
                readme_text = f.read()
        except:
            pass

    entry = find_entry_point(root, files)

    apps.append({
        "id": rel.replace(os.sep, "_").replace("-", "_"),
        "name": app_name.replace("_", " ").replace("-", " ").title(),
        "raw_name": app_name,
        "category": cat,
        "path": rel.replace(os.sep, "/"),
        "entry": entry,
        "has_requirements": has_req,
        "has_frontend": has_pkg,
        "description": find_readme_description(readme_text) or f"{cat} project: {app_name}",
        "files_count": len(files)
    })

# Filter out parent containers if children are indexed
paths = [a["path"] for a in apps]
filtered = []
for a in apps:
    # If another app has path that starts with a['path'] + '/', skip parent
    p = a["path"]
    is_parent = any(other != p and other.startswith(p + "/") for other in paths)
    if not is_parent:
        filtered.append(a)

filtered.sort(key=lambda x: (x["category"], x["name"]))

with open(os.path.join(BASE, "app_index.json"), "w", encoding="utf-8") as f:
    json.dump(filtered, f, indent=2, ensure_ascii=False)

print(f"Successfully indexed {len(filtered)} unique apps across all 15 categories!")
