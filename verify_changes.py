import sys
import os

# Add the project root to the path so we can import app
sys.path.append(os.path.abspath("d:/Projects/nationguard-nlp"))

from app.threat_model import brain

def test_morse():
    print("\n[TEST] Morse Code Detection")
    text = "... --- ..."
    result = brain.analyze_threat(text)
    morse_found = any(d['type'] == 'morse' for d in result['decoded_intel'])
    if morse_found:
        print("PASS: Morse code detected.")
    else:
        print("FAIL: Morse code NOT detected.")

def test_sentiment():
    print("\n[TEST] Sentiment Analysis")
    text = "I hate you and I will destroy everything."
    result = brain.analyze_threat(text)
    polarity = result['sentiment']['polarity']
    print(f"Polarity: {polarity}")
    if polarity < 0:
        print("PASS: Negative sentiment detected.")
    else:
        print("FAIL: Negative sentiment NOT detected.")

def test_ml_learning():
    print("\n[TEST] AI Learning (Feedback Loop)")
    # 1. Check prediction for a neutral phrase
    test_phrase = "The sky is blue today."
    prob_before = brain.predict_ml(test_phrase)
    print(f"Probability before training: {prob_before}")
    
    # 2. Teach it that this phrase is a THREAT (false teaching for test)
    print("Teaching: 'The sky is blue today' -> 'threat'")
    brain.learn(test_phrase, "threat")
    
    # 3. Check prediction again
    prob_after = brain.predict_ml(test_phrase)
    print(f"Probability after training: {prob_after}")
    
    if prob_after > prob_before:
        print("PASS: AI learned from feedback.")
    else:
        print("FAIL: AI did not update probability.")

if __name__ == "__main__":
    print("=== NationGuard Brain Verification ===")
    test_morse()
    test_sentiment()
    test_ml_learning()
