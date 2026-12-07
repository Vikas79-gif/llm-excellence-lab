#!/usr/bin/env python3
"""
Demo Voice AI Agent - Works without API keys (simulated TTS/STT)
Demonstrates the architecture of a voice agent.
"""
import os
import sys
import time
import threading
from datetime import datetime

# Mock OpenAI for demo purposes
class MockOpenAI:
    def __init__(self):
        pass
    class audio:
        class speech:
            @staticmethod
            def create(model, voice, input, instructions):
                class Response:
                    def stream_to_file(self, path):
                        # Create a fake audio file
                        with open(path, 'w', encoding='utf-8') as f:
                            f.write(f"MOCK AUDIO: {input[:50]}...")
                        print("[TTS] Generated audio file: " + path)
                        print("    Text: " + input[:80] + "...")
                return Response()

class VoiceTourAgent:
    """Simulates the AI Audio Tour Agent logic"""

    def __init__(self):
        self.client = MockOpenAI()

    def generate_tour_script(self, location, interests, duration):
        """Generate a tour script based on location and interests"""
        interest_text = ", ".join(interests)
        return f"""
Welcome to your personalized tour of {location}!
I'm your AI tour guide, and I've prepared a {duration}-minute journey focusing on {interest_text}.

============================================================
TOUR OVERVIEW
============================================================
Location: {location}
Duration: {duration} minutes
Interests: {interest_text}

============================================================
STOP 1: INTRODUCTION
============================================================
Welcome to {location}! This incredible location has a rich history
spanning centuries. As we begin our journey together, I want you to
imagine the stories these streets could tell...

============================================================
STOP 2: HISTORICAL HIGHLIGHTS
============================================================
{'Let me walk you through the most significant historical events that shaped this place...' if 'History' in interests else 'Moving on...'}

============================================================
STOP 3: ARCHITECTURE & LANDMARKS
============================================================
{'The architectural styles here are a beautiful blend of different eras...' if 'Architecture' in interests else 'Continuing our tour...'}

============================================================
STOP 4: CULINARY DELIGHTS
============================================================
{'No visit is complete without tasting the local flavors! The cuisine here...' if 'Culinary' in interests else 'Next stop...'}

============================================================
STOP 5: CULTURAL INSIGHTS
============================================================
{'The culture of {location} is vibrant and diverse...' if 'Culture' in interests else 'Wrapping up...'}

============================================================
TOUR COMPLETE
============================================================
Thank you for joining me on this journey through {location}!
I hope you've enjoyed discovering the history, architecture, and culture
of this remarkable place. Safe travels!
"""

    def text_to_speech(self, text, output_file="tour_output.mp3"):
        """Simulate TTS generation"""
        print("\n[TTS] Generating speech...")
        # In real app: self.client.audio.speech.create(...)
        # For demo, just save text file
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(text)
        print("[OK] Audio saved to: " + output_file)
        return output_file

def run_interactive_demo():
    print("="*70)
    print("AI AUDIO TOUR AGENT - DEMO MODE")
    print("="*70)
    print("This demo simulates the voice agent workflow without requiring")
    print("OpenAI API keys or audio hardware.")
    print("="*70)

    # Non-interactive mode (script runner, EOF, pipes) or EOFError: use defaults
    try:
        if not sys.stdin.isatty():
            raise Exception("Non-interactive")
        print("\nWhere would you like to explore?")
        location = input("   Enter a city, landmark, or location: ").strip() or "Paris, France"

        print("\nWhat interests you? (comma-separated)")
        print("   Options: History, Architecture, Culinary, Culture")
        interests_input = input("   Your interests: ").strip() or "History, Architecture"

        print("\nTour Duration (minutes):")
        duration_str = input("   Duration [10]: ").strip() or "10"
    except Exception:
        print("\n[MODE] Non-interactive - using defaults: Paris / History,Architecture / 10 min")
        location = "Paris, France"
        interests_input = "History, Architecture"
        duration_str = "10"

    interests = [i.strip().capitalize() for i in interests_input.split(",")]
    duration = duration_str
    try:
        duration = int(duration)
    except:
        duration = 10

    print(f"\n{'='*70}")
    print(f"Generating your personalized tour of {location}...")
    print(f"{'='*70}")

    # Create agent and generate
    agent = VoiceTourAgent()

    print("AI is crafting your tour script...")
    time.sleep(1)

    tour_script = agent.generate_tour_script(location, interests, duration)

    print("\nTOUR SCRIPT PREVIEW:")
    print("-" * 50)
    print(tour_script[:500] + "...")
    print("-" * 50)

    # Generate "audio"
    audio_file = agent.text_to_speech(tour_script)

    print(f"\n{'='*70}")
    print("TOUR GENERATED SUCCESSFULLY!")
    print(f"{'='*70}")
    print(f"Location: {location}")
    print(f"Interests: {', '.join(interests)}")
    print(f"Duration: {duration} minutes")
    print(f"Audio file: {audio_file}")
    print(f"\nIn the real app, this would:")
    print(f"   1. Call OpenAI GPT-4 to generate the tour content")
    print(f"   2. Use OpenAI TTS (gpt-4o-mini-tts) to create natural speech")
    print(f"   3. Play the audio in your browser or let you download it")
    print(f"   4. Use Streamlit for the beautiful web UI")
    print(f"{'='*70}")

if __name__ == "__main__":
    run_interactive_demo()