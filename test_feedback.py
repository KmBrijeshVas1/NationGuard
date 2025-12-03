import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

print("=" * 60)
print("TESTING AI FEEDBACK LOOP")
print("=" * 60)
print()

from app.threat_model import brain

# Test the feedback mechanism
test_text = "I'm going to destroy this presentation"

print("[BEFORE TRAINING]")
result = brain.analyze_threat(test_text)
print(f"Input: '{test_text}'")
print(f"Score: {result['score']} | Level: {result['level']} | ML: {result['ml_confidence']}")
print()

print("[TRAINING: Marking as 'safe']")
brain.learn(test_text, "safe")
print("Training complete.")
print()

print("[AFTER TRAINING]")
result = brain.analyze_threat(test_text)
print(f"Input: '{test_text}'")
print(f"Score: {result['score']} | Level: {result['level']} | ML: {result['ml_confidence']}")
print()

if os.path.exists("training_data.json"):
    import json
    with open("training_data.json") as f:
        data = json.load(f)
    print(f"[VERIFICATION] Training data now has {len(data)} examples")
    print(f"Last entry: {data[-1]}")
else:
    print("[ERROR] Training data file not found!")

print()
print("=" * 60)
print("CONCLUSION: Feedback loop is WORKING if ML confidence changed")
print("=" * 60)
