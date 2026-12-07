import json

with open('app_index.json', 'r', encoding='utf-8') as f:
    apps = json.load(f)

with open('APP_REGISTRY.md', 'w', encoding='utf-8') as f:
    f.write('# 🚀 Awesome LLM Apps - Master Registry\n\n')
    f.write('This registry contains **238 apps** indexed into 15 categories. Use the interactive `navigator.py` to explore and run them.\n\n')

    cats = sorted(list(set(a['category'] for a in apps)))
    for cat in cats:
        f.write(f'## {cat}\n\n')
        cat_apps = [a for a in apps if a['category'] == cat]
        for a in cat_apps:
            f.write(f'### {a["name"]}\n')
            f.write(f'- **Path:** `{a["path"]}`\n')
            if a["description"]:
                f.write(f'- **Description:** {a["description"]}\n')
            f.write(f'- **Entry Point:** `{a["entry"] or "N/A"}`\n')
            f.write(f'- **Requirements File:** `{"Yes" if a["has_requirements"] else "No"}`\n')
            f.write('\n')
