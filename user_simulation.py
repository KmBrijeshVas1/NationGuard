import sys
import os
import time

# Add project root to path
sys.path.append(os.path.abspath("d:/Projects/nationguard-nlp"))

from app.threat_model import brain, learn_feedback

def print_panel(title, content, color="cyan"):
    print(f"\n{'='*60}")
    print(f" {title.upper()}")
    print(f"{'='*60}")
    print(content)
    print(f"{'='*60}\n")

def simulate_user_action(action_name, input_text=None):
    print(f"\n>> USER ACTION: {action_name}")
    if input_text:
        print(f"   Input: \"{input_text}\"")
    time.sleep(0.5)

def run_simulation():
    print_panel("NationGuard NLP - User Simulation", "Starting session as Analyst 'Ghost'...", "green")

    # SCENARIO 1: The Safe Check
    simulate_user_action("Testing normal chatter", "The weather in Delhi is quite pleasant today.")
    result = brain.analyze_threat("The weather in Delhi is quite pleasant today.")
    print(f"   [SYSTEM]: Level={result['level']} | Score={result['score']} | {result['explanation']}")
    
    # SCENARIO 2: The Obvious Threat
    simulate_user_action("Testing known threat keywords", "We will plant the bomb at the station tonight.")
    result = brain.analyze_threat("We will plant the bomb at the station tonight.")
    print(f"   [SYSTEM]: Level={result['level']} | Score={result['score']} | {result['explanation']}")
    if result['score'] > 50:
        print("   [USER THOUGHT]: Good, it caught that.")

    # SCENARIO 3: The Sneaky Morse Code
    simulate_user_action("Testing hidden encryption", "Operation Blue Sky is active. ... --- ... send help.")
    result = brain.analyze_threat("Operation Blue Sky is active. ... --- ... send help.")
    print(f"   [SYSTEM]: Level={result['level']} | Score={result['score']}")
    for item in result['decoded_intel']:
        print(f"   [DECODED]: {item['meaning']}")
    
    # SCENARIO 4: The False Positive & Learning
    ambiguous_text = "I am going to kill this pizza."
    simulate_user_action("Testing slang/metaphor", ambiguous_text)
    result = brain.analyze_threat(ambiguous_text)
    print(f"   [SYSTEM]: Level={result['level']} | Score={result['score']} | Sentiment={result['sentiment']['polarity']}")
    
    if result['score'] > 20:
        print("   [USER THOUGHT]: It thinks I'm violent because I said 'kill'. I need to teach it.")
        simulate_user_action("Clicking 'Mark as Safe' (Feedback Loop)")
        learn_feedback(ambiguous_text, "safe")
        print("   [SYSTEM]: Feedback received. Retraining brain...")
        
        simulate_user_action("Re-analyzing the same text", ambiguous_text)
        result = brain.analyze_threat(ambiguous_text)
        print(f"   [SYSTEM]: Level={result['level']} | Score={result['score']} | ML Confidence={result['ml_confidence']}")
        print("   [USER THOUGHT]: Much better. It learned.")

    # SCENARIO 5: Contextual/Complex Threat
    complex_text = "The eagle has landed. We have the fertilizer and diesel ready for the party."
    simulate_user_action("Testing coded language + context", complex_text)
    result = brain.analyze_threat(complex_text)
    print(f"   [SYSTEM]: Level={result['level']} | Score={result['score']}")
    print(f"   [EXPLANATION]: {result['explanation']}")
    for item in result['decoded_intel']:
        print(f"   [INTEL]: {item['meaning']}")

    print_panel("Simulation Complete", "System performed as expected.", "green")

if __name__ == "__main__":
    run_simulation()
