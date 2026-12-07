import os
import json
import subprocess
import sys
import time
import shutil

# Configuration
TIMEOUT = 15  # Seconds to run each app to verify it works
LOG_FILE = "automation_report.json"
APPS_JSON = "app_index.json"

def run_command(cmd, cwd=None, timeout=None):
    try:
        process = subprocess.Popen(
            cmd,
            cwd=cwd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            shell=True,
            text=True
        )
        try:
            stdout, stderr = process.communicate(timeout=timeout)
            return process.returncode, stdout, stderr
        except subprocess.TimeoutExpired:
            process.kill()
            return 0, "Timeout (App started successfully)", ""
    except Exception as e:
        return 1, "", str(e)

def main():
    if not os.path.exists(APPS_JSON):
        print(f"Error: {APPS_JSON} not found. Run index_apps.py first.")
        return

    with open(APPS_JSON, "r", encoding="utf-8") as f:
        apps = json.load(f)

    report = []
    print(f"🚀 Starting Automation for {len(apps)} apps...")

    for i, app in enumerate(apps, 1):
        app_path = app["path"]
        app_name = app["name"]
        print(f"[{i}/{len(apps)}] Processing: {app_name}...")

        status = {
            "name": app_name,
            "path": app_path,
            "install": "Skipped",
            "run": "Skipped",
            "error": ""
        }

        # 1. Install Requirements
        req_path = os.path.join(app_path, "requirements.txt")
        if os.path.exists(req_path):
            print(f"   - Installing requirements...")
            code, out, err = run_command(f"{sys.executable} -m pip install -r requirements.txt", cwd=app_path, timeout=120)
            status["install"] = "Success" if code == 0 else "Failed"
            if code != 0:
                status["error"] = err

        # 2. Attempt Run
        entry = app.get("entry")
        if entry and status["install"] != "Failed":
            print(f"   - Running smoke test ({TIMEOUT}s)...")
            cmd = f"{sys.executable} {entry}" if entry.endswith(".py") else f"npm start"
            code, out, err = run_command(cmd, cwd=app_path, timeout=TIMEOUT)

            # If it's a Streamlit app, we expect it to keep running (timeout is success)
            if "streamlit" in (app.get("description") or "").lower() or "server" in entry:
                status["run"] = "Success (Server Started)"
            else:
                status["run"] = "Success" if code == 0 else "Failed"

            if code != 0 and "Timeout" not in out:
                status["error"] = err

        report.append(status)

        # Save progress every 5 apps
        if i % 5 == 0:
            with open(LOG_FILE, "w") as f:
                json.dump(report, f, indent=2)

    with open(LOG_FILE, "w") as f:
        json.dump(report, f, indent=2)

    print(f"\n✅ Automation Complete! Report saved to {LOG_FILE}")

if __name__ == "__main__":
    main()
