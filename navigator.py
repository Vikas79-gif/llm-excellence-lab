import json
import os
import subprocess
import sys

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    try:
        with open('app_index.json', 'r', encoding='utf-8') as f:
            apps = json.load(f)
    except Exception as e:
        print(f"Error loading app index: {e}")
        return

    categories = sorted(list(set(a['category'] for a in apps)))

    while True:
        clear()
        print("==================================================")
        print("🚀 AWESOME LLM APPS NAVIGATOR")
        print("==================================================")
        print(f"Total Apps: {len(apps)}")
        print("\nSelect a category:")
        for i, cat in enumerate(categories, 1):
            count = len([a for a in apps if a['category'] == cat])
            print(f"{i:2}. {cat} ({count})")
        print("\nQ. Quit")

        choice = input("\nChoice: ").strip().lower()
        if choice == 'q':
            break

        try:
            cat_idx = int(choice) - 1
            selected_cat = categories[cat_idx]
            browse_category(selected_cat, apps)
        except (ValueError, IndexError):
            continue

def browse_category(cat, apps):
    cat_apps = [a for a in apps if a['category'] == cat]

    while True:
        clear()
        print(f"==================================================")
        print(f"📂 {cat.upper()}")
        print(f"==================================================")
        for i, app in enumerate(cat_apps, 1):
            print(f"{i:2}. {app['name']}")
        print("\nB. Back to Categories")

        choice = input("\nSelect App (or B to go back): ").strip().lower()
        if choice == 'b':
            break

        try:
            app_idx = int(choice) - 1
            app = cat_apps[app_idx]
            inspect_app(app)
        except (ValueError, IndexError):
            continue

def inspect_app(app):
    while True:
        clear()
        print(f"==================================================")
        print(f"🚀 {app['name']}")
        print(f"==================================================")
        print(f"Category:    {app['category']}")
        print(f"Path:        {app['path']}")
        print(f"Entry Point: {app['entry'] or 'Unknown'}")
        print(f"Description:\n{app['description']}\n")

        print("Options:")
        print("1. [Show] README")
        print("2. [Run] Install Requirements")
        print("3. [Run] App (If possible)")
        print("B. Back")

        choice = input("\nChoice: ").strip().lower()
        if choice == 'b':
            break
        elif choice == '1':
            readme_path = os.path.join(app['path'], "README.md")
            if os.path.exists(readme_path):
                clear()
                with open(readme_path, 'r', encoding='utf-8') as f:
                    print(f.read())
                input("\nPress Enter to return...")
        elif choice == '2':
            path = app['path']
            if os.path.exists(os.path.join(path, "requirements.txt")):
                print(f"\nInstalling requirements in {path}...")
                subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], cwd=path)
                input("\nDone. Press Enter...")
            else:
                print("\nNo requirements.txt found.")
                input("\nPress Enter...")
        elif choice == '3':
            if not app['entry']:
                print("\nNo clear entry point found.")
                input("\nPress Enter...")
                continue

            entry_path = os.path.join(app['path'], app['entry'])
            print(f"\nAttempting to run: {entry_path}")
            print("Note: You may need to set environment variables (OPENAI_API_KEY, etc.) first.\n")

            if app['entry'].endswith('.py'):
                subprocess.run([sys.executable, app['entry']], cwd=app['path'])
            elif app['entry'] == 'package.json':
                print("Node.js project detected. Run 'npm install && npm start' in that folder.")

            input("\nProcess exited. Press Enter...")

if __name__ == "__main__":
    main()
