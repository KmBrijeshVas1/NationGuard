import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.threat_model import brain

print("=" * 60)
print("COMPREHENSIVE DIAGNOSTIC TEST")
print("=" * 60)
print()

# Test 1: Check if ML is actually being used
print("[TEST 1] ML Model Status")
print(f"Is Trained: {brain.is_trained}")
print(f"Model exists: {os.path.exists('model.pkl')}")
print(f"Vectorizer exists: {os.path.exists('vectorizer.pkl')}")
print()

# Test 2: Direct ML Prediction
print("[TEST 2] Testing ML Predictions")
tests = [
    "We will attack the city at dawn",
    "Hello, how are you today?",
    "I'm going to bomb this test"
]

for text in tests:
    ml_prob = brain.predict_ml(text)
    print(f"  '{text}' -> ML: {int(ml_prob*100)}%")
print()

# Test 3: Full Analysis (checking if context works)
print("[TEST 3] Contextual Analysis")
context_test = "I have the fertilizer and diesel ready for the party"
result = brain.analyze_threat(context_test)
print(f"Input: '{context_test}'")
print(f"Score: {result['score']}")
print(f"Level: {result['level']}")
print(f"ML Confidence: {result['ml_confidence']}")
print(f"Decoded Intel: {len(result['decoded_intel'])} items")
print(f"Keywords: {len(result['keywords'])}")
print()

# Test 4: NLP Extraction
print("[TEST 4] NLP Extraction")
print(f"Verbs: {result['linguistics']['verbs']}")
print(f"Nouns: {result['linguistics']['nouns']}")
print(f"Noun Phrases: {result['linguistics']['noun_phrases']}")
print()

# Test 5: Check dataset size
if os.path.exists("training_data.json"):
    import json
    with open("training_data.json") as f:
        data = json.load(f)
    print(f"[INFO] Training data size: {len(data)} examples")
    if len(data) > 5000:
        print("  [WARNING] Large dataset may cause slowness!")
else:
    print("[ERROR] No training data found!")

print()
print("=" * 60)
