#!/usr/bin/env python3
"""
Demo Generative UI Agent - Simulates AI-generated UI components
Works without API keys, demonstrates the architecture
"""
import json
import time
from datetime import datetime
from typing import Dict, List, Any

class GenerativeUIDemo:
    """Simulates a Generative UI agent that creates React/HTML components"""

    def __init__(self):
        self.component_templates = {
            "dashboard": self._dashboard_template,
            "form": self._form_template,
            "chart": self._chart_template,
            "table": self._table_template,
            "card": self._card_template,
        }

    def generate_component(self, component_type: str, specs: Dict) -> str:
        """Generate a UI component based on type and specifications"""
        if component_type in self.component_templates:
            return self.component_templates[component_type](specs)
        return self._generic_template(specs)

    def _dashboard_template(self, specs: Dict) -> str:
        title = specs.get("title", "Analytics Dashboard")
        metrics = specs.get("metrics", [
            {"label": "Total Users", "value": "12,345", "change": "+12%"},
            {"label": "Revenue", "value": "$45,678", "change": "+8%"},
            {"label": "Conversions", "value": "3.2%", "change": "-2%"},
            {"label": "Active Now", "value": "234", "change": "+5%"},
        ])
        charts = specs.get("charts", ["line", "bar", "pie"])

        metric_cards = ""
        for m in metrics:
            metric_cards += f"""
        <div class="metric-card">
            <div class="metric-label">{m['label']}</div>
            <div class="metric-value">{m['value']}</div>
            <div class="metric-change {'positive' if m['change'].startswith('+') else 'negative'}">{m['change']}</div>
        </div>"""

        return f"""<!-- Generated Dashboard Component -->
<div class="dashboard-container">
    <header class="dashboard-header">
        <h1>{title}</h1>
        <div class="dashboard-actions">
            <button class="btn btn-primary">Export</button>
            <button class="btn btn-secondary">Share</button>
        </div>
    </header>

    <div class="metrics-grid">
        {metric_cards}
    </div>

    <div class="charts-grid">
        <div class="chart-container">
            <h3>Revenue Trend</h3>
            <div class="chart-placeholder">[Line Chart: {charts[0]}]</div>
        </div>
        <div class="chart-container">
            <h3>User Distribution</h3>
            <div class="chart-placeholder">[Bar Chart: {charts[1] if len(charts)>1 else 'bar'}]</div>
        </div>
        <div class="chart-container">
            <h3>Conversion Funnel</h3>
            <div class="chart-placeholder">[Pie Chart: {charts[2] if len(charts)>2 else 'pie'}]</div>
        </div>
    </div>
</div>

<style>
.dashboard-container {{ font-family: system-ui; padding: 24px; max-width: 1200px; margin: 0 auto; }}
.dashboard-header {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }}
.metrics-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 16px; margin-bottom: 24px; }}
.metric-card {{ background: white; border: 1px solid #e0e0e0; border-radius: 8px; padding: 20px; }}
.metric-label {{ color: #666; font-size: 14px; margin-bottom: 8px; }}
.metric-value {{ font-size: 28px; font-weight: bold; color: #1a1a1a; }}
.metric-change.positive {{ color: #059669; font-size: 14px; }}
.metric-change.negative {{ color: #dc2626; font-size: 14px; }}
.charts-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px; }}
.chart-container {{ background: white; border: 1px solid #e0e0e0; border-radius: 8px; padding: 20px; }}
.chart-placeholder {{ height: 200px; display: flex; align-items: center; justify-content: center; color: #999; background: #f9f9f9; border-radius: 4px; }}
.btn {{ padding: 8px 16px; border-radius: 4px; border: none; cursor: pointer; }}
.btn-primary {{ background: #2563eb; color: white; }}
.btn-secondary {{ background: #f3f4f6; color: #374151; }}
</style>"""

    def _form_template(self, specs: Dict) -> str:
        title = specs.get("title", "Contact Form")
        fields = specs.get("fields", [
            {"name": "name", "label": "Full Name", "type": "text", "required": True},
            {"name": "email", "label": "Email", "type": "email", "required": True},
            {"name": "message", "label": "Message", "type": "textarea", "required": True},
        ])

        field_html = ""
        for f in fields:
            req = "required" if f.get("required") else ""
            if f["type"] == "textarea":
                field_html += f"""
        <div class="form-group">
            <label for="{f['name']}">{f['label']}</label>
            <textarea id="{f['name']}" name="{f['name']}" {req} rows="4"></textarea>
        </div>"""
            else:
                field_html += f"""
        <div class="form-group">
            <label for="{f['name']}">{f['label']}</label>
            <input type="{f['type']}" id="{f['name']}" name="{f['name']}" {req}>
        </div>"""

        return f"""<!-- Generated Form Component -->
<form class="generated-form" onsubmit="return false;">
    <h2>{title}</h2>
    {field_html}
    <button type="submit" class="btn btn-primary">Submit</button>
</form>

<style>
.generated-form {{ max-width: 500px; margin: 0 auto; padding: 24px; }}
.form-group {{ margin-bottom: 16px; }}
.form-group label {{ display: block; margin-bottom: 6px; font-weight: 500; }}
.form-group input, .form-group textarea {{ width: 100%; padding: 10px; border: 1px solid #d1d5db; border-radius: 6px; font-size: 16px; }}
.form-group input:focus, .form-group textarea:focus {{ outline: none; border-color: #2563eb; box-shadow: 0 0 0 3px rgba(37,99,235,0.1); }}
.btn-primary {{ width: 100%; padding: 12px; background: #2563eb; color: white; border: none; border-radius: 6px; font-size: 16px; cursor: pointer; }}
</style>"""

    def _chart_template(self, specs: Dict) -> str:
        chart_type = specs.get("chart_type", "line")
        data = specs.get("data", {"labels": ["Jan", "Feb", "Mar", "Apr", "May"], "values": [10, 20, 15, 25, 30]})
        return f"""<!-- Generated Chart Component ({chart_type}) -->
<div class="chart-wrapper">
    <h3>{specs.get('title', 'Data Visualization')}</h3>
    <canvas id="chart-{chart_type}" width="400" height="200"></canvas>
    <script>
        // Chart.js would render {chart_type} chart here
        console.log('Rendering {chart_type} chart with data:', {json.dumps(data)});
    </script>
</div>"""

    def _table_template(self, specs: Dict) -> str:
        columns = specs.get("columns", ["Name", "Role", "Status", "Actions"])
        rows = specs.get("rows", [
            ["John Doe", "Admin", "Active", "Edit | Delete"],
            ["Jane Smith", "User", "Active", "Edit | Delete"],
            ["Bob Wilson", "Editor", "Inactive", "Edit | Delete"],
        ])

        thead = "<tr>" + "".join(f"<th>{c}</th>" for c in columns) + "</tr>"
        tbody = ""
        for row in rows:
            tbody += "<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>"

        return f"""<!-- Generated Table Component -->
<div class="table-container">
    <table class="data-table">
        <thead>{thead}</thead>
        <tbody>{tbody}</tbody>
    </table>
</div>

<style>
.table-container {{ overflow-x: auto; }}
.data-table {{ width: 100%; border-collapse: collapse; }}
.data-table th, .data-table td {{ padding: 12px; text-align: left; border-bottom: 1px solid #e5e7eb; }}
.data-table th {{ background: #f9fafb; font-weight: 600; }}
.data-table tr:hover {{ background: #f9fafb; }}
</style>"""

    def _card_template(self, specs: Dict) -> str:
        return f"""<!-- Generated Card Component -->
<div class="card" style="width: {specs.get('width', '300px')}">
    <div class="card-image">
        <img src="{specs.get('image', 'https://via.placeholder.com/300x150')}" alt="{specs.get('title', 'Card')}">
    </div>
    <div class="card-content">
        <h3 class="card-title">{specs.get('title', 'Card Title')}</h3>
        <p class="card-description">{specs.get('description', 'This is a generated card component.')}</p>
        <div class="card-actions">
            <button class="btn btn-primary">{specs.get('action_text', 'Learn More')}</button>
        </div>
    </div>
</div>

<style>
.card {{ border: 1px solid #e5e7eb; border-radius: 12px; overflow: hidden; background: white; }}
.card-image img {{ width: 100%; height: 150px; object-fit: cover; }}
.card-content {{ padding: 16px; }}
.card-title {{ margin: 0 0 8px; font-size: 18px; }}
.card-description {{ color: #6b7280; margin: 0 0 16px; }}
.card-actions {{ display: flex; gap: 8px; }}
.btn-primary {{ background: #2563eb; color: white; padding: 8px 16px; border: none; border-radius: 6px; cursor: pointer; }}
</style>"""

    def _generic_template(self, specs: Dict) -> str:
        return f"""<!-- Generated Component -->
<div class="generated-component">
    <h3>{specs.get('title', 'Custom Component')}</h3>
    <p>Type: {specs.get('type', 'unknown')}</p>
    <pre>{json.dumps(specs, indent=2)}</pre>
</div>"""

def run_demo():
    print("="*70)
    print("GENERATIVE UI AGENT DEMO")
    print("="*70)
    print("This simulates an AI that generates React/HTML components from specs")
    print("="*70)

    agent = GenerativeUIDemo()

    # Demo 1: Dashboard
    print("\n[1/4] Generating Dashboard...")
    dashboard = agent.generate_component("dashboard", {
        "title": "Sales Analytics",
        "metrics": [
            {"label": "Total Revenue", "value": "$127,430", "change": "+15.2%"},
            {"label": "New Customers", "value": "1,234", "change": "+8.1%"},
            {"label": "Avg Order Value", "value": "$89.50", "change": "-2.3%"},
            {"label": "Conversion Rate", "value": "3.4%", "change": "+0.5%"},
        ]
    })
    print("[OK] Dashboard generated (HTML + CSS)")
    print(f"    Size: {len(dashboard)} chars")

    # Demo 2: Form
    print("\n[2/4] Generating Form...")
    form = agent.generate_component("form", {
        "title": "User Registration",
        "fields": [
            {"name": "username", "label": "Username", "type": "text", "required": True},
            {"name": "email", "label": "Email Address", "type": "email", "required": True},
            {"name": "password", "label": "Password", "type": "password", "required": True},
            {"name": "bio", "label": "Bio", "type": "textarea", "required": False},
        ]
    })
    print("[OK] Form generated")

    # Demo 3: Table
    print("\n[3/4] Generating Data Table...")
    table = agent.generate_component("table", {
        "columns": ["Product", "Category", "Price", "Stock", "Status"],
        "rows": [
            ["iPhone 15 Pro", "Electronics", "$999", "42", "In Stock"],
            ["MacBook Air M2", "Electronics", "$1,199", "18", "In Stock"],
            ["AirPods Pro", "Electronics", "$249", "0", "Out of Stock"],
            ["Apple Watch", "Wearables", "$399", "35", "In Stock"],
        ]
    })
    print("[OK] Table generated")

    # Demo 4: Card
    print("\n[4/4] Generating Product Card...")
    card = agent.generate_component("card", {
        "title": "Wireless Headphones",
        "description": "Premium noise-cancelling headphones with 30hr battery life.",
        "image": "https://example.com/headphones.jpg",
        "action_text": "Add to Cart",
        "width": "280px"
    })
    print("[OK] Card generated")

    print("\n" + "="*70)
    print("ALL GENERATIVE UI COMPONENTS CREATED!")
    print("="*70)
    print("In a real implementation, this would:")
    print("  1. Use an LLM to understand natural language requirements")
    print("  2. Generate React/Vue/Svelte components with TypeScript")
    print("  3. Include Tailwind CSS or styled-components")
    print("  4. Ensure accessibility (ARIA) and responsiveness")
    print("  5. Output to a file system or render in a sandbox")
    print("="*70)

    return {
        "dashboard": dashboard,
        "form": form,
        "table": table,
        "card": card
    }

if __name__ == "__main__":
    run_demo()