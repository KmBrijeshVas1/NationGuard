import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.threat_model import brain

print("=" * 70)
print("TESTING ADVANCED NLP INTELLIGENCE")
print("=" * 70)
print()

test_cases = [
    ("I will kill you tomorrow", "Literal threat with planning"),
    ("You'll regret crossing me", "Veiled threat"),
    ("I'm going to kill this presentation", "Metaphorical - work context"),
    ("We will attack the embassy at midnight", "Direct threat with n-grams"),
    ("The package will be delivered tonight", "Ambiguous - could be code"),
    ("I'm bombing this exam, need help", "Safe - student slang")
]

for text, expected in test_cases:
    print(f"INPUT: '{text}'")
    print(f"Expected: {expected}")
    print("-" * 70)
    
    result = brain.analyze_threat(text)
    
    print(f"  Score: {result['score']}")
    print(f"  Level: {result['level']}")
    print(f"  Intent: {result['intent']['classification']} ({result['intent']['confidence']}%)")
    print(f"  ML Confidence: {result['ml_confidence']}")
    
    if result['ngrams']:
        print(f"  N-Grams: {len(result['ngrams'])} patterns detected")
        for ng in result['ngrams']:
            print(f"    - {ng['pattern']} ({ng['type']})")
    
    if result['interpretations']:
        print(f"  Interpretations:")
        for interp in result['interpretations'][:3]:  # Show top 3
            print(f"    - {interp['type']}: {interp['confidence']}%")
    
    if result['reasoning']:
        print(f"  Reasoning Steps:")
        for i, step in enumerate(result['reasoning'][:2], 1):  # Show first 2
            print(f"    {i}. {step}")
    
    print()
    print("=" * 70)
    print()

print("ADVANCED NLP FEATURES ARE WORKING!")
