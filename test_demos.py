#!/usr/bin/env python3
"""
Test both demos non-interactively
"""
import sys
sys.path.insert(0, ".")

# Import the demo classes directly
from demo_rag_agent import LocalRAGDemo, LIBRARIES_AVAILABLE

print("="*70)
print("TESTING RAG DEMO")
print("="*70)

# Test RAG
rag = LocalRAGDemo()
rag.initialize()

test_queries = [
    "What is RAG?",
    "How do vector databases work?",
    "What are embedding models?",
    "Explain the RAG pipeline"
]

for query in test_queries:
    print(f"\nQuery: {query}")
    results = rag.search(query, top_k=2)
    print(f"  Found {len(results)} results:")
    for i, doc in enumerate(results, 1):
        print(f"  {i}. {doc['title']} (score: {doc['score']:.3f})")
    answer = rag.generate_answer(query, results)
    print(f"  Answer preview: {answer[:150]}...")

print("\n" + "="*70)
print("TESTING VOICE DEMO")
print("="*70)

# Test Voice Agent
from demo_voice_agent import VoiceTourAgent

agent = VoiceTourAgent()
location = "Tokyo, Japan"
interests = ["History", "Culture", "Culinary"]
duration = 15

print(f"Generating tour for: {location}")
print(f"Interests: {interests}")
print(f"Duration: {duration} min")

tour_script = agent.generate_tour_script(location, interests, duration)
print(f"\nTour script generated ({len(tour_script)} chars)")
print(f"Preview: {tour_script[:200]}...")

audio_file = agent.text_to_speech(tour_script)
print(f"\nAudio file created: {audio_file}")

print("\n" + "="*70)
print("BOTH DEMOS WORKING!")
print("="*70)