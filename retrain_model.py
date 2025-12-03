import sys
import os

# Add project root to path
sys.path.append(os.path.abspath("d:/Projects/nationguard-nlp"))

def reset_brain():
    print("Resetting AI Brain...")
    
    # Delete old files to force re-initialization with new seed data
    files_to_remove = ["training_data.json", "model.pkl", "vectorizer.pkl"]
    for f in files_to_remove:
        path = os.path.join("d:/Projects/nationguard-nlp", f)
        if os.path.exists(path):
            os.remove(path)
            print(f"Deleted {f}")
    
    # Import brain to trigger initialization
    from app.threat_model import brain
    print("Brain re-initialized with new dataset.")
    
    # Test a prediction
    test_text = "Watch your back because something bad is coming"
    result = brain.analyze_threat(test_text)
    print(f"\nTest Prediction: '{test_text}'")
    print(f"Score: {result['score']}")
    print(f"Level: {result['level']}")
    print(f"ML Confidence: {result['ml_confidence']}")

if __name__ == "__main__":
    reset_brain()
