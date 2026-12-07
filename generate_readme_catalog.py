"""Regenerate the Full App Catalog section in README.md from app_index.json.

Idempotent: content between the CATALOG markers is replaced, everything else
in README.md is untouched. Run:  python generate_readme_catalog.py
"""
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
BEGIN = "<!-- CATALOG:BEGIN — do not edit between these lines; regenerate with generate_readme_catalog.py -->"
END = "<!-- CATALOG:END -->"

# Display order + labels
ORDER = [
    ("Multi-agent Teams", "🤝 Multi-agent Teams"),
    ("AI Agent Framework Crash Courses", "🎓 AI Agent Framework Crash Courses"),
    ("RAG (Retrieval Augmented Generation)", "🔎 RAG (Retrieval Augmented Generation)"),
    ("Advanced AI Agents", "🚀 Advanced AI Agents"),
    ("Starter AI Agents", "🌱 Starter AI Agents"),
    ("Generative UI and Agentic Frontends", "🎨 Generative UI and Agentic Frontends"),
    ("Standalone Apps & Tools", "🧰 Standalone Apps & Tools"),
    ("Agent Skills", "🛠️ Agent Skills"),
    ("MCP AI Agents", "🔌 MCP AI Agents"),
    ("Chat with X", "💬 Chat with X"),
    ("LLM Apps with Memory", "🧠 LLM Apps with Memory"),
    ("Voice AI Agents", "🎙️ Voice AI Agents"),
    ("Always-on Agents", "⏰ Always-on Agents"),
    ("LLM Fine-tuning", "🎯 LLM Fine-tuning"),
    ("LLM Optimization Tools", "⚡ LLM Optimization Tools"),
]


def clean_desc(e):
    """Make the description safe for embedding in README.md.

    Descriptions sometimes contain markdown links relative to the app's own
    folder (e.g. `agent.md`). Re-root them at the app path so they resolve
    from the repo root; leave external URLs and anchors untouched.
    """
    import re

    desc = e.get("description") or ""
    base = e["path"]

    def fix(m):
        text, target = m.group(1), m.group(2)
        if target.startswith(("http://", "https://", "#")):
            return m.group(0)
        return f"[{text}]({base}/{target})"

    return re.sub(r"\[([^\]]*)\]\(([^)]+)\)", fix, desc)


def target_for(e):
    """GitHub-relative link target: entry file if it exists, else the app folder."""
    t = e["path"]
    if e.get("entry") and os.path.isfile(os.path.join(ROOT, t, e["entry"])):
        return f"{t}/{e['entry']}"
    return t


def main():
    idx = json.load(open(os.path.join(ROOT, "app_index.json"), encoding="utf-8"))
    by_cat = {}
    for e in idx:
        by_cat.setdefault(e["category"], []).append(e)
    for cat in by_cat:
        by_cat[cat].sort(key=lambda e: e["name"].lower())

    lines = [BEGIN, "", '<a id="full-app-catalog"></a>', "## 13 · 🔗 Full App Catalog — every app, linked", ""]
    total = sum(len(by_cat.get(cat, [])) for cat, _ in ORDER)
    lines.append(f"_{total} apps across {len(ORDER)} categories — click any name to jump to its source._")
    lines.append("")
    for cat, label in ORDER:
        apps = by_cat.get(cat, [])
        lines.append(f"<details>")
        lines.append(f"<summary><strong>{label}</strong> — {len(apps)} apps</summary>")
        lines.append("")
        for e in apps:
            desc = f" — {clean_desc(e)}" if clean_desc(e) else ""
            lines.append(f"- [{e['name']}]({target_for(e)}){desc}")
        lines.append("")
        lines.append("</details>")
        lines.append("")
    lines += [
        "> 💡 Every entry links straight to its source (entry file when present, app folder otherwise).",
        "> Explore interactively: `python navigator.py`",
        "",
    ]
    lines.append(END)

    readme = os.path.join(ROOT, "README.md")
    text = open(readme, encoding="utf-8").read()
    if BEGIN in text and END in text:
        i, j = text.index(BEGIN), text.index(END) + len(END)
        text = text[:i] + "\n".join(lines) + text[j:]
    else:
        text = text.rstrip() + "\n\n" + "\n".join(lines) + "\n"
    open(readme, "w", encoding="utf-8").write(text)
    print(f"Catalog written: {total} apps across {len(ORDER)} categories")


if __name__ == "__main__":
    main()
