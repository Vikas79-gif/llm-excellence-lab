#!/usr/bin/env python3
"""
Demo: Remaining Categories (7 in one)
- Starter AI Agents (simple tool-use loop)
- Advanced AI Agents (planning + reflection)
- Always-on Agents (scheduled/background jobs)
- Standalone Apps & Tools (CLI utility)
- LLM Optimization Tools (prompt caching, token counting)
- LLM Fine-tuning (data prep pipeline)
- AI Agent Framework Crash Courses (CrewAI/AutoGen/Agno/LangGraph patterns)
"""
import json
import time
from datetime import datetime
from typing import Dict, List, Any, Callable


# ============================================================
# 1. STARTER AI AGENTS - simple ReAct-style tool loop
# ============================================================
class StarterAgent:
    """ReAct pattern: Reason -> Act -> Observe -> loop"""

    def __init__(self):
        self.tools: Dict[str, Callable] = {
            "calculator": lambda expr: str(eval(expr, {"__builtins__": {}})),
            "get_time": lambda _: datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "word_count": lambda text: str(len(text.split())),
        }
        self.trace: List[str] = []

    def run(self, task: str) -> str:
        self.trace.append(f"THOUGHT: I need to handle '{task}'")
        # simple keyword routing (a real LLM would decide)
        if any(op in task for op in "+-*/") and any(c.isdigit() for c in task):
            expr = "".join(ch for ch in task if ch in "0123456789+-*/(). ")
            self.trace.append(f"ACTION: calculator('{expr.strip()}')")
            obs = self.tools["calculator"](expr.strip())
        elif "time" in task.lower():
            self.trace.append("ACTION: get_time()")
            obs = self.tools["get_time"]("")
        else:
            self.trace.append(f"ACTION: word_count('{task}')")
            obs = self.tools["word_count"](task)
        self.trace.append(f"OBSERVATION: {obs}")
        self.trace.append(f"ANSWER: {obs}")
        return obs


# ============================================================
# 2. ADVANCED AI AGENTS - plan -> execute -> reflect
# ============================================================
class AdvancedAgent:
    """Plan-and-execute with self-reflection loop"""

    def __init__(self, max_reflections: int = 2):
        self.max_reflections = max_reflections

    def solve(self, goal: str) -> Dict:
        plan = [
            f"Decompose goal: {goal}",
            "Gather required information",
            "Execute main action",
            "Validate the result",
        ]
        iterations = []
        quality = 0.55  # simulated initial confidence
        for i in range(1 + self.max_reflections):
            step_results = [f"completed: {p}" for p in plan]
            critique = None
            if quality < 0.8:
                critique = "Result missing edge-case handling; refine approach"
                plan.append(f"Refinement {i}: handle edge cases")
                quality = min(0.95, quality + 0.22)
            iterations.append({
                "iteration": i + 1,
                "steps": step_results,
                "reflection": critique,
                "confidence": round(quality, 2),
            })
            if quality >= 0.8:
                break
        return {"goal": goal, "final_confidence": quality, "iterations": iterations}


# ============================================================
# 3. ALWAYS-ON AGENTS - scheduler with recurring jobs
# ============================================================
class AlwaysOnAgent:
    """Simulates background/scheduled agent jobs (cron-like)"""

    def __init__(self):
        self.jobs: List[Dict] = []

    def register(self, name: str, interval_sec: int, action: Callable):
        self.jobs.append({"name": name, "interval": interval_sec,
                          "action": action, "last_run": None, "runs": 0})
        print(f"[SCHEDULER] Registered '{name}' every {interval_sec}s")

    def tick(self):
        now = time.time()
        for job in self.jobs:
            due = job["last_run"] is None or (now - job["last_run"]) >= job["interval"]
            if due:
                out = job["action"]()
                job["last_run"] = now
                job["runs"] += 1
                print(f"  [RUN] {job['name']} -> {out}")


# ============================================================
# 4. STANDALONE APPS & TOOLS - batch file renamer utility
# ============================================================
def standalone_tool_demo():
    files = ["Report FINAL v2.docx", "IMG_20240101.jpg", "notes.txt",
             "Report final v3.docx", "IMG_20240102.jpg"]
    print(f"[TOOL] Input files: {files}")
    # normalize names
    renamed = []
    for f in files:
        base, ext = f.rsplit(".", 1)
        clean = "_".join(w.lower() for w in base.split())
        renamed.append(f"{clean}.{ext.lower()}")
    print(f"[TOOL] Normalized:  {renamed}")
    dupes = len(files) - len(set(renamed))
    print(f"[TOOL] Potential collisions after rename: {dupes}")
    return renamed


# ============================================================
# 5. LLM OPTIMIZATION TOOLS - token counting + prompt caching
# ============================================================
def llm_optimization_demo():
    # ~4 chars per token heuristic
    system_prompt = "You are a helpful assistant specialized in data analysis. " * 50  # long static prompt
    user_msgs = ["Analyze Q1 sales", "Analyze Q2 sales", "Analyze Q3 sales"]

    sys_tokens = len(system_prompt) // 4
    print(f"[OPTIMIZE] System prompt: {sys_tokens} tokens (cacheable)")

    uncached_total, cached_total = 0, 0
    for i, m in enumerate(user_msgs):
        u_tokens = len(m) // 4
        uncached_total += sys_tokens + u_tokens
        # first call pays full price; cached input often ~10% of cost
        cached_total += (sys_tokens * 0.1 if i > 0 else sys_tokens) + u_tokens

    savings = 1 - cached_total / uncached_total
    print(f"[OPTIMIZE] 3 calls WITHOUT caching: ~{uncached_total} billable input tokens")
    print(f"[OPTIMIZE] 3 calls WITH prompt caching: ~{int(cached_total)} billable tokens")
    print(f"[OPTIMIZE] Cost saving: ~{savings:.0%}")
    # batching demo
    print(f"[OPTIMIZE] Batching 3 requests into 1 call saves 2x network round-trips")
    return savings


# ============================================================
# 6. LLM FINE-TUNING - training data prep pipeline
# ============================================================
def fine_tuning_demo():
    raw = [
        "User: How do I reset my password? Assistant: Go to Settings > Security > Reset Password.",
        "User: What is your refund policy? Assistant: Refunds are available within 30 days of purchase.",
        "User: Do you ship internationally? Assistant: Yes, we ship to over 40 countries.",
    ]
    print("[FINE-TUNE] Stage 1: Collect raw conversations ->", len(raw), "samples")
    # Convert to chat format
    jsonl = []
    for line in raw:
        parts = line.split(" Assistant: ")
        user_msg = parts[0].replace("User: ", "")
        asst_msg = parts[1]
        jsonl.append({"messages": [
            {"role": "system", "content": "You are a customer support agent."},
            {"role": "user", "content": user_msg},
            {"role": "assistant", "content": asst_msg},
        ]})
    print(f"[FINE-TUNE] Stage 2: Converted to chat-JSONL format ({len(jsonl)} records)")
    print("[FINE-TUNE] Sample record:")
    print("   ", json.dumps(jsonl[0], indent=2)[:300])
    # validation
    valid = all("messages" in r and len(r["messages"]) == 3 for r in jsonl)
    print(f"[FINE-TUNE] Stage 3: Validation passed: {valid}")
    print("[FINE-TUNE] Stage 4: Ready for training (e.g. OpenAI/Unsloth/LoRA)")
    return jsonl


# ============================================================
# 7. FRAMEWORK CRASH COURSE - compare orchestration styles
# ============================================================
def frameworks_demo():
    patterns = {
        "CrewAI":   {"style": "Role-based crews", "example": "researcher + writer + reviewer collaborate on a report"},
        "AutoGen":  {"style": "Conversable agents", "example": "two agents chat back-and-forth until task done"},
        "LangGraph":{"style": "State graph", "example": "nodes/edges with conditional routing and checkpoints"},
        "Agno":     {"style": "Lightweight native agents", "example": "agent with tools + memory + knowledge in few lines"},
        "Google ADK":{"style": "Multi-agent hierarchy", "example": "root agent delegates to sub-agents"},
    }
    print("[FRAMEWORKS] Orchestration patterns:")
    for name, info in patterns.items():
        print(f"  - {name:12s} | {info['style']:22s} | {info['example']}")


def run_demo():
    print("="*70)
    print("REMAINING CATEGORIES DEMO (7 categories)")
    print("="*70)

    print("\n[1/7] STARTER AI AGENTS (ReAct loop)")
    print("-"*40)
    agent = StarterAgent()
    for task in ["What is 25 * 8 + 10?", "What time is it now?", "Count the words in this sentence"]:
        print(f"  Task: {task}")
        ans = agent.run(task)
        print(f"  -> {ans}")
    print("  Trace:", " -> ".join(t.split(":")[0] for t in agent.trace[-4:]))

    print("\n[2/7] ADVANCED AI AGENTS (plan-reflect loop)")
    print("-"*40)
    adv = AdvancedAgent()
    result = adv.solve("Write a production-ready API with auth")
    print(f"  Goal: {result['goal']}")
    for it in result["iterations"]:
        print(f"  Iter {it['iteration']}: confidence={it['confidence']} reflection={it['reflection']}")

    print("\n[3/7] ALWAYS-ON AGENTS (scheduler)")
    print("-"*40)
    always_on = AlwaysOnAgent()
    always_on.register("inbox-checker", 2, lambda: "0 new urgent emails")
    always_on.register("price-watcher", 3, lambda: "GPU prices unchanged")
    for t in range(1, 8):
        print(f"  tick {t}:")
        always_on.tick()
        time.sleep(0.2)

    print("\n[4/7] STANDALONE APPS & TOOLS")
    print("-"*40)
    standalone_tool_demo()

    print("\n[5/7] LLM OPTIMIZATION TOOLS")
    print("-"*40)
    llm_optimization_demo()

    print("\n[6/7] LLM FINE-TUNING")
    print("-"*40)
    fine_tuning_demo()

    print("\n[7/7] FRAMEWORK CRASH COURSES")
    print("-"*40)
    frameworks_demo()

    print("\n" + "="*70)
    print("ALL 15 CATEGORIES NOW DEMONSTRATED!")
    print("="*70)


if __name__ == "__main__":
    run_demo()
