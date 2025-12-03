import json
import random
import os

# --- VOCABULARY FOR GENERATION ---

threat_actors = [
    "The cell", "We", "The group", "Our agents", "The sleeper unit", "The resistance",
    "The brotherhood", "The operatives", "The shadow team", "The militia",
    "I", "He", "They", "The commander", "The asset"
]

threat_actions = [
    "will detonate", "plans to attack", "is targeting", "will destroy", "is plotting against",
    "has planted", "will execute", "is monitoring", "will strike", "will eliminate",
    "is smuggling", "will hijack", "is sabotaging", "will burn", "is weaponizing"
]

threat_targets = [
    "the city center", "the capital", "the infrastructure", "the bridge", "the parliament",
    "the airport", "the train station", "the embassy", "the power grid", "the water supply",
    "the vip", "the convoy", "the military base", "the police station", "the crowd"
]

threat_modifiers = [
    "at dawn", "tonight", "without mercy", "for the cause", "to send a message",
    "using the package", "with the device", "covertly", "immediately", "as planned",
    "with extreme prejudice", "silently", "under cover of darkness"
]

safe_actors = [
    "The teacher", "My friend", "The doctor", "The engineer", "The student",
    "I", "We", "The team", "The family", "The tourists",
    "The chef", "The artist", "The musician", "The developer", "The gamer"
]

safe_actions = [
    "is visiting", "loves", "will repair", "is studying", "is photographing",
    "will cook", "is playing", "will build", "is designing", "will paint",
    "is reading about", "will travel to", "is cleaning", "will buy", "is watching"
]

safe_targets = [
    "the museum", "the park", "the library", "the code", "the dinner",
    "the movie", "the game", "the house", "the car", "the garden",
    "the school", "the hospital", "the concert", "the website", "the book"
]

safe_modifiers = [
    "with joy", "tomorrow", "carefully", "for fun", "to learn",
    "with friends", "at home", "peacefully", "enthusiastically", "later",
    "beautifully", "skillfully", "happily"
]

def generate_data(num_samples=5000):
    dataset = []
    
    print(f"Generating {num_samples} synthetic examples...")
    
    # Generate Threats
    for _ in range(num_samples // 2):
        sentence = f"{random.choice(threat_actors)} {random.choice(threat_actions)} {random.choice(threat_targets)} {random.choice(threat_modifiers)}."
        dataset.append((sentence, "threat"))
        
    # Generate Safe
    for _ in range(num_samples // 2):
        sentence = f"{random.choice(safe_actors)} {random.choice(safe_actions)} {random.choice(safe_targets)} {random.choice(safe_modifiers)}."
        dataset.append((sentence, "safe"))
        
    # Shuffle
    random.shuffle(dataset)
    
    output_file = "large_training_data.json"
    with open(output_file, "w") as f:
        json.dump(dataset, f)
        
    print(f"Success! Saved to {output_file}")
    print(f"Total Size: {len(dataset)} examples.")

if __name__ == "__main__":
    generate_data(10000) # Generate 10,000 examples
