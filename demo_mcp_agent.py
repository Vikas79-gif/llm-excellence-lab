#!/usr/bin/env python3
"""
Demo MCP (Model Context Protocol) Agent - Simulates MCP client/server architecture
Shows how agents can connect to external tools via MCP
"""
import json
import time
from typing import Dict, List, Any
from datetime import datetime

class MockMCPServer:
    """Simulates an MCP server providing tools"""

    def __init__(self, name: str, tools: List[Dict]):
        self.name = name
        self.tools = {t["name"]: t for t in tools}
        self.resources = {}

    def list_tools(self) -> List[Dict]:
        return list(self.tools.values())

    def call_tool(self, name: str, arguments: Dict) -> Dict:
        if name not in self.tools:
            return {"error": f"Tool {name} not found"}

        tool = self.tools[name]
        # Simulate tool execution
        return self._simulate_tool(name, arguments)

    def _simulate_tool(self, name: str, args: Dict) -> Dict:
        simulations = {
            "read_file": lambda a: {"content": f"[Mock content of {a.get('path', 'file.txt')}]", "mimeType": "text/plain"},
            "write_file": lambda a: {"success": True, "path": a.get('path')},
            "list_directory": lambda a: {"files": ["file1.txt", "file2.py", "data.csv"]},
            "search_web": lambda a: {"results": [{"title": f"Result for {a.get('query')}", "url": "https://example.com"}]},
            "github_list_repos": lambda a: {"repos": ["repo1", "repo2", "repo3"]},
            "github_create_issue": lambda a: {"issue": {"number": 42, "title": a.get('title'), "state": "open"}},
            "browser_navigate": lambda a: {"url": a.get('url'), "title": "Page Title", "content": "Page content..."},
            "browser_click": lambda a: {"success": True, "selector": a.get('selector')},
            "browser_screenshot": lambda a: {"image": "base64_encoded_png_data"},
        }

        if name in simulations:
            return simulations[name](args)
        return {"result": f"Executed {name} with {args}"}


class MCPAgentDemo:
    """Demonstrates an agent that uses MCP servers"""

    def __init__(self):
        self.servers = {}
        self.conversation_history = []

    def add_server(self, server: MockMCPServer):
        self.servers[server.name] = server
        print(f"[MCP] Connected to server: {server.name}")
        print(f"       Available tools: {', '.join(server.tools.keys())}")

    def list_all_tools(self) -> Dict[str, List]:
        return {name: server.list_tools() for name, server in self.servers.items()}

    def execute_task(self, task: str) -> str:
        """Simulate agent reasoning and tool use"""
        self.conversation_history.append({"role": "user", "content": task})

        print(f"\n[AGENT] Task: {task}")
        print("[AGENT] Analyzing available tools...")

        # Simple task routing based on keywords
        tools_used = []
        results = []

        if "file" in task.lower() or "read" in task.lower() or "write" in task.lower():
            if "filesystem" in self.servers:
                print("[AGENT] Using filesystem server...")
                if "read" in task.lower():
                    result = self.servers["filesystem"].call_tool("read_file", {"path": "example.txt"})
                    tools_used.append("filesystem.read_file")
                else:
                    result = self.servers["filesystem"].call_tool("write_file", {"path": "output.txt", "content": "Generated content"})
                    tools_used.append("filesystem.write_file")
                results.append(result)

        if "github" in task.lower() or "repo" in task.lower() or "issue" in task.lower():
            if "github" in self.servers:
                print("[AGENT] Using GitHub server...")
                result = self.servers["github"].call_tool("github_list_repos", {})
                tools_used.append("github.github_list_repos")
                results.append(result)

        if "web" in task.lower() or "search" in task.lower() or "browse" in task.lower():
            if "browser" in self.servers:
                print("[AGENT] Using browser server...")
                result = self.servers["browser"].call_tool("browser_navigate", {"url": "https://example.com"})
                tools_used.append("browser.browser_navigate")
                results.append(result)

        if not tools_used:
            print("[AGENT] No specific server matched, using general reasoning...")
            results.append({"response": f"I'll help you with: {task}"})

        response = f"Task completed using tools: {', '.join(tools_used) if tools_used else 'general reasoning'}"
        self.conversation_history.append({"role": "assistant", "content": response, "tools_used": tools_used})

        return response

    def show_history(self):
        print("\n" + "="*50)
        print("CONVERSATION HISTORY")
        print("="*50)
        for msg in self.conversation_history:
            role = msg["role"].upper()
            content = msg["content"][:100] + "..." if len(msg["content"]) > 100 else msg["content"]
            print(f"[{role}] {content}")
            if "tools_used" in msg:
                print(f"       Tools: {msg['tools_used']}")

def run_demo():
    print("="*70)
    print("MCP (MODEL CONTEXT PROTOCOL) AGENT DEMO")
    print("="*70)
    print("This simulates how agents connect to external tools via MCP")
    print("="*70)

    agent = MCPAgentDemo()

    # Setup mock MCP servers
    fs_server = MockMCPServer("filesystem", [
        {"name": "read_file", "description": "Read a file from disk", "parameters": {"path": "string"}},
        {"name": "write_file", "description": "Write a file to disk", "parameters": {"path": "string", "content": "string"}},
        {"name": "list_directory", "description": "List files in a directory", "parameters": {"path": "string"}},
    ])

    github_server = MockMCPServer("github", [
        {"name": "github_list_repos", "description": "List repositories", "parameters": {}},
        {"name": "github_create_issue", "description": "Create an issue", "parameters": {"title": "string", "body": "string"}},
    ])

    browser_server = MockMCPServer("browser", [
        {"name": "browser_navigate", "description": "Navigate to URL", "parameters": {"url": "string"}},
        {"name": "browser_click", "description": "Click element", "parameters": {"selector": "string"}},
        {"name": "browser_screenshot", "description": "Take screenshot", "parameters": {}},
    ])

    # Connect servers
    agent.add_server(fs_server)
    agent.add_server(github_server)
    agent.add_server(browser_server)

    print(f"\n[MCP] Total servers connected: {len(agent.servers)}")
    print(f"[MCP] Total tools available: {sum(len(s.list_tools()) for s in agent.servers.values())}")

    # Demo tasks
    tasks = [
        "Read the configuration file at config.yaml",
        "List all my GitHub repositories",
        "Search for 'MCP protocol' on the web",
        "Create a GitHub issue titled 'Add MCP support'",
        "Take a screenshot of the dashboard page",
    ]

    print("\n" + "="*70)
    print("EXECUTING DEMO TASKS")
    print("="*70)

    for i, task in enumerate(tasks, 1):
        print(f"\n--- Task {i}/{len(tasks)} ---")
        result = agent.execute_task(task)
        print(f"[RESULT] {result}")
        time.sleep(0.5)

    agent.show_history()

    print("\n" + "="*70)
    print("MCP AGENT DEMO COMPLETE!")
    print("="*70)
    print("In a real implementation:")
    print("  1. Agent discovers MCP servers via stdio/SSE/HTTP")
    print("  2. Tools are dynamically registered with schemas")
    print("  3. LLM decides which tools to call based on task")
    print("  4. Results fed back to LLM for next reasoning step")
    print("  5. Servers can be: filesystem, GitHub, browser, DB, APIs, etc.")
    print("="*70)

if __name__ == "__main__":
    run_demo()