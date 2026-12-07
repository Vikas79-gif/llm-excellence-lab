#!/usr/bin/env python3
"""
Demo LLM Memory & Chat with X - Simulates conversational memory and document querying
"""
import json
from datetime import datetime
from typing import Dict, List, Any

class LLMMemoryDemo:
    """Simulates persistent memory for LLM agents (episodic, semantic, working memory)"""

    def __init__(self):
        self.episodic_memory = []  # Past interactions/events
        self.semantic_memory = {}  # Facts and knowledge graph
        self.working_memory = {}   # Current session state

    def remember_episode(self, event: str, metadata: Dict = None):
        episode = {
            "timestamp": datetime.now().isoformat(),
            "event": event,
            "metadata": metadata or {}
        }
        self.episodic_memory.append(episode)
        print(f"[MEMORY] Recorded episode: {event}")

    def store_fact(self, key: str, value: Any, category: str = "general"):
        if category not in self.semantic_memory:
            self.semantic_memory[category] = {}
        self.semantic_memory[category][key] = value
        print(f"[MEMORY] Stored fact [{category}] {key} = {value}")

    def recall_facts(self, query: str) -> List[Dict]:
        results = []
        for cat, facts in self.semantic_memory.items():
            for k, v in facts.items():
                if query.lower() in k.lower() or query.lower() in str(v).lower():
                    results.append({"category": cat, "key": k, "value": v})
        return results

    def get_summary(self) -> Dict:
        return {
            "total_episodes": len(self.episodic_memory),
            "semantic_categories": list(self.semantic_memory.keys()),
            "total_facts": sum(len(facts) for facts in self.semantic_memory.values()),
            "working_memory_keys": list(self.working_memory.keys())
        }


class ChatWithXDemo:
    """Simulates 'Chat with X' (PDF, CSV, Website, Database) capabilities"""

    def __init__(self):
        self.sources = {}

    def load_source(self, name: str, source_type: str, content: str):
        self.sources[name] = {
            "type": source_type,
            "content": content,
            "chunks": content.split("\n\n"),
            "loaded_at": datetime.now().isoformat()
        }
        print(f"[CHAT-WITH-X] Loaded '{name}' ({source_type}), {len(content)} chars, {len(self.sources[name]['chunks'])} chunks")

    def query(self, source_name: str, question: str) -> str:
        if source_name not in self.sources:
            return f"Source '{source_name}' not loaded."

        source = self.sources[source_name]
        # Simple keyword search across chunks
        relevant_chunks = [c for c in source["chunks"] if any(w.lower() in c.lower() for w in question.split() if len(w) > 3)]

        if not relevant_chunks:
            relevant_chunks = source["chunks"][:1]  # Fallback to first chunk

        context = "\n".join(relevant_chunks)
        answer = f"Based on '{source_name}' ({source['type']}), answering '{question}':\nFound relevant information: {context[:200]}..."
        return answer


def run_demo():
    print("="*70)
    print("LLM MEMORY & CHAT WITH X DEMO")
    print("="*70)
    print("Demonstrating persistent memory and document querying capabilities")
    print("="*70)

    # 1. Memory Demo
    print("\n[1/2] LLM MEMORY DEMO")
    print("-" * 40)
    memory = LLMMemoryDemo()

    memory.remember_episode("User asked about deploying AI models on Kubernetes", {"topic": "devops", "model": "llama3"})
    memory.remember_episode("User preferred Python over JavaScript for backend scripts", {"preference": "language"})

    memory.store_fact("preferred_language", "Python", "preferences")
    memory.store_fact("default_vector_db", "FAISS / Chroma", "architecture")
    memory.store_fact("cloud_provider", "AWS", "infrastructure")

    print("\nRecalling facts about 'Python':")
    results = memory.recall_facts("Python")
    for r in results:
        print(f"  -> [{r['category']}] {r['key']} = {r['value']}")

    print("\nMemory Summary:")
    print(json.dumps(memory.get_summary(), indent=2))

    # 2. Chat with X Demo
    print("\n[2/2] CHAT WITH X DEMO")
    print("-" * 40)
    chat_x = ChatWithXDemo()

    chat_x.load_source("annual_report.pdf", "PDF",
        "Company XYZ Annual Report 2025.\n\n"
        "Financial Highlights: Total revenue reached $125 million, representing a 24% year-over-year growth. "
        "Operating income was $32 million, up from $25 million in 2024.\n\n"
        "Strategic Initiatives: Expansion into European markets drove 40% of new customer acquisition. "
        "R&D investment increased to $18 million, focusing on generative AI and automation."
    )

    chat_x.load_source("database_schema.sql", "Database",
        "CREATE TABLE users (id INT PRIMARY KEY, name VARCHAR(100), email VARCHAR(100));\n\n"
        "CREATE TABLE orders (id INT PRIMARY KEY, user_id INT, total DECIMAL(10,2), created_at TIMESTAMP);\n\n"
        "CREATE TABLE products (id INT PRIMARY KEY, title VARCHAR(200), price DECIMAL(10,2), stock INT);"
    )

    print("\nQuerying 'annual_report.pdf':")
    ans1 = chat_x.query("annual_report.pdf", "What was the total revenue and growth?")
    print(f"  Q: What was the total revenue and growth?")
    print(f"  A: {ans1}")

    print("\nQuerying 'database_schema.sql':")
    ans2 = chat_x.query("database_schema.sql", "What tables are in the database?")
    print(f"  Q: What tables are in the database?")
    print(f"  A: {ans2}")

    print("\n" + "="*70)
    print("MEMORY & CHAT WITH X DEMO COMPLETE!")
    print("="*70)

if __name__ == "__main__":
    run_demo()
