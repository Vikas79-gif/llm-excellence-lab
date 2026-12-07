import os
import sys
import asyncio
from autogen import (
    SwarmAgent,
    SwarmResult,
    initiate_swarm_chat,
    AFTER_WORK
)

# Read API Key from environment
api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("ANTHROPIC_API_KEY")

if not api_key:
    print("⚠️ Please set OPENAI_API_KEY environment variable to run the live Swarm demo.")
    sys.exit(1)

llm_config = {"config_list": [{"model": "gpt-4o-mini", "api_key": api_key}]}

context_variables = {
    "story": None,
    "gameplay": None,
    "visuals": None,
    "tech": None,
}

def update_story_overview(story_summary: str, context_variables: dict) -> SwarmResult:
    context_variables["story"] = story_summary
    print("\n--- [Swarm Update] Story Agent finished overview ---")
    return SwarmResult(agent="gameplay_agent", context_variables=context_variables)

def update_gameplay_overview(gameplay_summary: str, context_variables: dict) -> SwarmResult:
    context_variables["gameplay"] = gameplay_summary
    print("\n--- [Swarm Update] Gameplay Agent finished overview ---")
    return SwarmResult(agent="visuals_agent", context_variables=context_variables)

def update_visuals_overview(visuals_summary: str, context_variables: dict) -> SwarmResult:
    context_variables["visuals"] = visuals_summary
    print("\n--- [Swarm Update] Visuals Agent finished overview ---")
    return SwarmResult(agent="tech_agent", context_variables=context_variables)

def update_tech_overview(tech_summary: str, context_variables: dict) -> SwarmResult:
    context_variables["tech"] = tech_summary
    print("\n--- [Swarm Update] Tech Agent finished overview ---")
    return SwarmResult(agent="story_agent", context_variables=context_variables)

story_agent = SwarmAgent(
    name="story_agent",
    system_message="""You are an experienced game story designer. Craft a rich narrative, character arcs, and world-building based on user input.
    Call `update_story_overview` when done.""",
    llm_config=llm_config,
    functions=[update_story_overview]
)

gameplay_agent = SwarmAgent(
    name="gameplay_agent",
    system_message="""You are a senior game mechanics designer. Create core loops, progression, and controls.
    Call `update_gameplay_overview` when done.""",
    llm_config=llm_config,
    functions=[update_gameplay_overview]
)

visuals_agent = SwarmAgent(
    name="visuals_agent",
    system_message="""You are an art director. Define the visual style guide, animations, and sound direction.
    Call `update_visuals_overview` when done.""",
    llm_config=llm_config,
    functions=[update_visuals_overview]
)

tech_agent = SwarmAgent(
    name="tech_agent",
    system_message="""You are a technical director. Recommend the engine, tools, architecture, and pipeline.
    Call `update_tech_overview` when done.""",
    llm_config=llm_config,
    functions=[update_tech_overview]
)

prompt = """
Design a Game Concept:
- Vibe: Dark Cyberpunk Detective with Magic
- Game Type: RPG / Mystery
- Target Audience: Young Adults
- Core Mechanics: Investigation, Spell-casting, Cybernetic Hacking
"""

print("🚀 Starting AI Game Design Agent Team (AutoGen Swarm)...")
print(f"Prompt: {prompt}")

try:
    chat_result, context_variables, last_agent = initiate_swarm_chat(
        initial_agent=story_agent,
        agents=[story_agent, gameplay_agent, visuals_agent, tech_agent],
        messages=prompt,
        context_variables=context_variables,
        max_rounds=6
    )
    print("\n================ FINAL GAME DESIGN DOCUMENT ================")
    for k, v in context_variables.items():
        print(f"\n### {k.upper()} DESIGN:")
        print(v or "Not completed.")
except Exception as e:
        print(f"Error executing Swarm: {e}")
