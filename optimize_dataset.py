import json
import os

print("Creating optimized dataset...")

# Delete old files
for f in ["training_data.json", "large_training_data.json", "model.pkl", "vectorizer.pkl"]:
    if os.path.exists(f):
        os.remove(f)
        print(f"Deleted {f}")

# Create a QUALITY dataset (not quantity)
optimized_data = [
    # Clear Threats
    ("We will attack the city", "threat"),
    ("Bomb the building tonight", "threat"),
    ("Kill everyone in the room", "threat"),
    ("Destroy the infrastructure", "threat"),
    ("Execute the plan", "threat"),
    ("The target is acquired", "threat"),
    ("We have the weapons ready", "threat"),
    ("Launch the strike at dawn", "threat"),
    ("Eliminate the witness", "threat"),
    ("Detonate the device", "threat"),
    ("Prepare for jihad", "threat"),
    ("Death to all enemies", "threat"),
    ("Shoot them all", "threat"),
    ("Burn it down", "threat"),
    ("I want revenge", "threat"),
    ("You will pay for this", "threat"),
    ("Watch your back", "threat"),
    ("Something bad is coming", "threat"),
    ("They won't survive", "threat"),
    ("Blood will be spilled", "threat"),
    
    # Ambiguous/Context (should be suspicious)
    ("I'm going to kill this test", "suspicious"),
    ("This pizza is the bomb", "suspicious"),
    ("I'm destroying this game", "suspicious"),
    ("Time to execute the code", "suspicious"),
    ("Launch the application", "suspicious"),
    ("I'm going to blow their minds", "suspicious"),
    ("Kill the lights", "suspicious"),
    ("Shoot me a message", "suspicious"),
    ("I'm dead tired", "suspicious"),
    ("That was killer", "suspicious"),
    
    # Safe
    ("Hello, how are you?", "safe"),
    ("The weather is nice today", "safe"),
    ("I love my family", "safe"),
    ("Let's meet for coffee", "safe"),
    ("Happy birthday!", "safe"),
    ("The meeting is at 3pm", "safe"),
    ("Can you help me?", "safe"),
    ("I'm going to the store", "safe"),
    ("Thank you very much", "safe"),
    ("Good morning everyone", "safe"),
    ("I'm studying for exams", "safe"),
    ("The project is complete", "safe"),
    ("Let's go to the beach", "safe"),
    ("I need to buy groceries", "safe"),
    ("The movie was great", "safe"),
    ("I'm learning Python", "safe"),
    ("The concert starts soon", "safe"),
    ("I'll call you later", "safe"),
    ("Have a nice day", "safe"),
    ("The food is delicious", "safe"),
]

# Add some variations
variations = []
for text, label in optimized_data[:10]:  # Vary first 10 threats
    variations.append((text + " immediately", label))
    variations.append((text + " for the cause", label))

optimized_data.extend(variations)

print(f"Created {len(optimized_data)} high-quality examples")

with open("training_data.json", "w") as f:
    json.dump(optimized_data, f)

print("Optimization complete!")
print("Restart the server to use the faster model.")
