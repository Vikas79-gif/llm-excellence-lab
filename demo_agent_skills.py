#!/usr/bin/env python3
"""
Demo Agent Skills - Simulates various agent skills from the repo
Includes: scope-creep-detector, first-reader, thinking-out-loud, project-graveyard
"""
import json
import re
from datetime import datetime
from typing import Dict, List, Any

class ScopeCreepDetector:
    """Detects scope creep in project requirements"""

    def __init__(self):
        self.baseline_scope = None
        self.changes = []

    def set_baseline(self, requirements: List[str]):
        self.baseline_scope = set(requirements)
        print(f"[SCOPE] Baseline set with {len(requirements)} requirements")

    def analyze_changes(self, new_requirements: List[str]) -> Dict:
        new_set = set(new_requirements)
        added = new_set - self.baseline_scope
        removed = self.baseline_scope - new_set
        unchanged = self.baseline_scope & new_set

        creep_score = len(added) / max(len(self.baseline_scope), 1)

        result = {
            "timestamp": datetime.now().isoformat(),
            "added": list(added),
            "removed": list(removed),
            "unchanged": list(unchanged),
            "creep_score": creep_score,
            "risk_level": "HIGH" if creep_score > 0.5 else "MEDIUM" if creep_score > 0.2 else "LOW"
        }
        self.changes.append(result)
        return result

    def generate_report(self) -> str:
        if not self.changes:
            return "No changes analyzed yet."

        latest = self.changes[-1]
        report = f"""
SCOPE CREEP ANALYSIS REPORT
===========================
Baseline Requirements: {len(self.baseline_scope)}
Current Requirements: {len(self.baseline_scope) + len(latest['added']) - len(latest['removed'])}

Changes Detected:
  Added: {len(latest['added'])} items
  Removed: {len(latest['removed'])} items
  Unchanged: {len(latest['unchanged'])} items

Creep Score: {latest['creep_score']:.2%}
Risk Level: {latest['risk_level']}

Added Items:
{chr(10).join(f'  + {item}' for item in latest['added']) or '  (none)'}

Removed Items:
{chr(10).join(f'  - {item}' for item in latest['removed']) or '  (none)'}
"""
        return report


class FirstReader:
    """Analyzes code/files on first read to provide context"""

    def __init__(self):
        self.analyses = {}

    def analyze_file(self, filepath: str, content: str) -> Dict:
        """Analyze a file and extract key information"""
        lines = content.split('\n')

        analysis = {
            "filepath": filepath,
            "lines": len(lines),
            "size_bytes": len(content.encode('utf-8')),
            "language": self._detect_language(filepath),
            "imports": self._extract_imports(content),
            "functions": self._extract_functions(content),
            "classes": self._extract_classes(content),
            "complexity": self._estimate_complexity(content),
            "summary": self._generate_summary(filepath, content),
            "timestamp": datetime.now().isoformat()
        }

        self.analyses[filepath] = analysis
        return analysis

    def _detect_language(self, filepath: str) -> str:
        ext = filepath.split('.')[-1].lower()
        lang_map = {
            'py': 'Python', 'js': 'JavaScript', 'ts': 'TypeScript',
            'jsx': 'React', 'tsx': 'React TS', 'java': 'Java',
            'cpp': 'C++', 'cs': 'C#', 'go': 'Go', 'rs': 'Rust'
        }
        return lang_map.get(ext, 'Unknown')

    def _extract_imports(self, content: str) -> List[str]:
        imports = []
        for line in content.split('\n'):
            line = line.strip()
            if line.startswith('import ') or line.startswith('from '):
                imports.append(line)
            elif line.startswith('const ') and 'require(' in line:
                imports.append(line)
        return imports[:20]  # Limit

    def _extract_functions(self, content: str) -> List[str]:
        functions = []
        for line in content.split('\n'):
            line = line.strip()
            if line.startswith('def ') or line.startswith('function ') or re.match(r'const \w+ = \(.*\) =>', line):
                functions.append(line[:80])
        return functions[:15]

    def _extract_classes(self, content: str) -> List[str]:
        classes = []
        for line in content.split('\n'):
            line = line.strip()
            if line.startswith('class '):
                classes.append(line[:80])
        return classes[:10]

    def _estimate_complexity(self, content: str) -> str:
        lines = len(content.split('\n'))
        if lines < 50: return "LOW"
        elif lines < 200: return "MEDIUM"
        elif lines < 500: return "HIGH"
        return "VERY HIGH"

    def _generate_summary(self, filepath: str, content: str) -> str:
        name = filepath.split('/')[-1]
        lang = self._detect_language(filepath)
        funcs = len(self._extract_functions(content))
        classes = len(self._extract_classes(content))
        return f"{name} ({lang}): ~{funcs} functions, {classes} classes"


class ThinkingOutLoud:
    """Simulates chain-of-thought reasoning for agents"""

    def __init__(self):
        self.thoughts = []

    def think(self, problem: str, steps: List[str] = None) -> Dict:
        """Record thinking process for a problem"""
        if steps is None:
            steps = self._generate_steps(problem)

        thought_record = {
            "problem": problem,
            "steps": steps,
            "conclusion": steps[-1] if steps else "No conclusion",
            "timestamp": datetime.now().isoformat()
        }
        self.thoughts.append(thought_record)
        return thought_record

    def _generate_steps(self, problem: str) -> List[str]:
        # Simulate reasoning steps
        return [
            f"Understanding the problem: {problem}",
            "Breaking down into sub-problems",
            "Identifying required information",
            "Formulating approach",
            "Executing solution",
            "Verifying result"
        ]

    def get_reasoning_trace(self, index: int = -1) -> str:
        if not self.thoughts:
            return "No thoughts recorded."
        t = self.thoughts[index]
        trace = f"PROBLEM: {t['problem']}\n\nREASONING:\n"
        for i, step in enumerate(t['steps'], 1):
            trace += f"  {i}. {step}\n"
        trace += f"\nCONCLUSION: {t['conclusion']}"
        return trace


class ProjectGraveyard:
    """Tracks abandoned/failed projects and learns from them"""

    def __init__(self):
        self.projects = []

    def add_project(self, name: str, description: str, reason: str, lessons: List[str]) -> Dict:
        project = {
            "name": name,
            "description": description,
            "reason": reason,
            "lessons": lessons,
            "date_added": datetime.now().isoformat(),
            "id": len(self.projects) + 1
        }
        self.projects.append(project)
        return project

    def analyze_patterns(self) -> Dict:
        if not self.projects:
            return {"message": "No projects in graveyard"}

        reasons = {}
        for p in self.projects:
            key = p['reason'][:30]
            reasons[key] = reasons.get(key, 0) + 1

        all_lessons = []
        for p in self.projects:
            all_lessons.extend(p['lessons'])

        return {
            "total_projects": len(self.projects),
            "common_reasons": sorted(reasons.items(), key=lambda x: -x[1])[:5],
            "total_lessons": len(all_lessons),
            "unique_lessons": list(set(all_lessons))
        }

    def generate_report(self) -> str:
        analysis = self.analyze_patterns()
        if "message" in analysis:
            return analysis["message"]

        report = f"""
PROJECT GRAVEYARD ANALYSIS
==========================
Total Archived Projects: {analysis['total_projects']}

Common Failure Reasons:
{chr(10).join(f'  {reason}: {count} projects' for reason, count in analysis['common_reasons'])}

Key Lessons Learned ({analysis['total_lessons']} total):
{chr(10).join(f'  - {lesson}' for lesson in analysis['unique_lessons'][:10])}
"""
        return report


def run_demo():
    print("="*70)
    print("AGENT SKILLS DEMO")
    print("="*70)
    print("Demonstrating 4 key agent skills from the repository")
    print("="*70)

    # 1. Scope Creep Detector
    print("\n[1/4] SCOPE CREEP DETECTOR")
    print("-" * 40)
    detector = ScopeCreepDetector()
    detector.set_baseline([
        "User authentication (login/register)",
        "Dashboard with metrics",
        "Data export to CSV",
        "Email notifications"
    ])

    # Simulate scope changes
    result = detector.analyze_changes([
        "User authentication (login/register)",
        "Dashboard with metrics",
        "Data export to CSV, PDF, Excel",
        "Email notifications",
        "SMS notifications",
        "Slack integration",
        "Mobile app",
        "AI-powered insights",
        "Real-time collaboration"
    ])
    print(detector.generate_report())

    # 2. First Reader
    print("\n[2/4] FIRST READER")
    print("-" * 40)
    reader = FirstReader()
    sample_code = '''
import os
import json
from typing import List, Dict

class DataProcessor:
    def __init__(self, config_path: str):
        self.config = self.load_config(config_path)

    def load_config(self, path: str) -> Dict:
        with open(path) as f:
            return json.load(f)

    def process(self, data: List[Dict]) -> List[Dict]:
        results = []
        for item in data:
            if self.validate(item):
                results.append(self.transform(item))
        return results

    def validate(self, item: Dict) -> bool:
        return 'id' in item and 'value' in item

    def transform(self, item: Dict) -> Dict:
        return {'id': item['id'], 'processed': item['value'] * 2}

def main():
    processor = DataProcessor('config.json')
    data = [{'id': 1, 'value': 10}, {'id': 2, 'value': 20}]
    print(processor.process(data))
'''
    analysis = reader.analyze_file("data_processor.py", sample_code)
    print(f"File: {analysis['filepath']}")
    print(f"Language: {analysis['language']}")
    print(f"Lines: {analysis['lines']}")
    print(f"Complexity: {analysis['complexity']}")
    print(f"Imports: {analysis['imports']}")
    print(f"Classes: {analysis['classes']}")
    print(f"Functions: {analysis['functions']}")
    print(f"Summary: {analysis['summary']}")

    # 3. Thinking Out Loud
    print("\n[3/4] THINKING OUT LOUD")
    print("-" * 40)
    thinker = ThinkingOutLoud()
    thought = thinker.think("How to implement a rate limiter for an API?")
    print(thinker.get_reasoning_trace())

    # 4. Project Graveyard
    print("\n[4/4] PROJECT GRAVEYARD")
    print("-" * 40)
    graveyard = ProjectGraveyard()
    graveyard.add_project(
        "AI Chatbot v1",
        "Customer support chatbot",
        "Scope creep - kept adding features without MVP",
        ["Define MVP clearly", "Say no to non-critical features", "Set hard deadlines"]
    )
    graveyard.add_project(
        "Data Pipeline",
        "ETL pipeline for analytics",
        "Technical debt - no tests, fragile code",
        ["Write tests first", "Refactor regularly", "Document architecture"]
    )
    graveyard.add_project(
        "Mobile App",
        "Cross-platform mobile app",
        "Team burnout - unrealistic timeline",
        ["Realistic estimation", "Sustainable pace", "Buffer time"]
    )
    print(graveyard.generate_report())

    print("\n" + "="*70)
    print("ALL AGENT SKILLS DEMONSTRATED!")
    print("="*70)
    print("These skills can be composed into agents for:")
    print("  - Project management (scope + graveyard)")
    print("  - Code review (first-reader + thinking)")
    print("  - Autonomous development (all combined)")
    print("="*70)


if __name__ == "__main__":
    run_demo()