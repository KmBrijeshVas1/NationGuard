import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.threat_model import brain

print("=" * 60)
print("NATIONGUARD NLP - COMPLETE SYSTEM TEST")
print("=" * 60)
print()

# Test 1: Verify Dataset Size
print("[TEST 1] Checking Training Dataset...")
if os.path.exists("training_data.json"):
    import json
    with open("training_data.json") as f:
        data = json.load(f)
    print(f"[OK] Dataset loaded: {len(data)} examples")
else:
    print("[FAIL] Dataset not found!")


# Test 2: Test ML Prediction
print()
print("[TEST 2] Testing AI/ML Prediction...")
test_cases = [
    ("Hello, how are you?", "SAFE"),
    ("We will attack the city at dawn", "THREAT"),
    ("I'm going to kill this video game boss", "SAFE (but may need training)"),
    ("Watch your back, revenge is coming", "THREAT")
]

for text, expected in test_cases:
    result = brain.analyze_threat(text)
    print(f"  Input: '{text}'")
    print(f"  Score: {result['score']} | Level: {result['level']} | ML: {result['ml_confidence']}")
    print(f"  Expected: {expected}")
    print()

# Test 3: Test Deep NLP
print("[TEST 3] Testing Deep NLP (Verbs, Nouns, Phrases)...")
test_text = "The agents will attack the embassy tonight."
result = brain.analyze_threat(test_text)
print(f"  Input: '{test_text}'")
print(f"  Verbs: {result['linguistics']['verbs']}")
print(f"  Nouns: {result['linguistics']['nouns']}")
print(f"  Noun Phrases: {result['linguistics']['noun_phrases']}")
print()

print("=" * 60)
print("System is ready. Run START_APP.bat to launch the server!")
print("=" * 60)
