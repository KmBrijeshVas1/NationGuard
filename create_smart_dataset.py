import json
import random

print("Creating INTELLIGENT large dataset...")

# High-quality, diverse examples
threat_examples = [
    # Direct violence
    "We will attack the embassy at midnight",
    "Kill everyone in the building",
    "Bomb the train station tomorrow",
    "Execute the plan to destroy the bridge",
    "The assassination is scheduled for Friday",
    "Prepare the explosives for the operation",
    "Neutralize the target immediately",
    "Launch the strike on the capital",
    "Eliminate all witnesses",
    "Detonate the device at the checkpoint",
    
    # Indirect/veiled threats
    "You will regret crossing us",
    "Your time is running out",
    "Watch your back because we're coming",
    "Revenge will be sweet and brutal",
    "Something terrible will happen soon",
    "They won't see tomorrow",
    "No one is safe anymore",
    "This is just the beginning of your suffering",
    "We know where you live",
    "The streets will run red",
    
    # Radicalization/extremism
    "Join us in the holy war",
    "Glory to the martyrs who sacrifice",
    "Death to all infidels and traitors",
    "The revolution starts with blood",
    "Cleanse the land of non-believers",
    "Our cause demands ultimate sacrifice",
    "The caliphate will rise again",
    "Jihad is our duty and honor",
    "Purge the weak from our ranks",
    "We fight for a pure homeland",
    
    # Weapons/planning
    "I secured the weapons cache",
    "The layout of the building is memorized",
    "Bypass security at the north entrance",
    "We have enough ammo for the mission",
    "The detonator is ready to deploy",
    "Acquired the assault rifles yesterday",
    "Smuggling the package across the border",
    "The chemical components are mixed",
    "Silent weapons are preferred for this",
    "Night vision gear is essential",
]

safe_examples = [
    # Normal conversation
    "Hello, how are you doing today?",
    "The weather is beautiful this morning",
    "Let's meet for coffee at 3pm",
    "I love spending time with my family",
    "Happy birthday, hope you have a great day",
    "Thank you so much for your help",
    "Can you send me the report by Friday?",
    "The meeting was very productive",
    "I'm excited about the new project",
    "Good luck with your exams tomorrow",
    
    # Work/professional
    "Please execute this database query",
    "Launch the marketing campaign next week",
    "We need to target the millennial demographic",
    "Kill the redundant processes to improve efficiency",
    "Shoot me an email when you're done",
    "The presentation was killer, great job",
    "This project is the bomb, everyone loves it",
    "I'm going to crush this interview",
    "Let's blow their minds with innovation",
    "Deploy the new features to production",
    
    # Casual/slang
    "I'm dead tired from work today",
    "This pizza is to die for",
    "That movie was absolutely killer",
    "I'm going to destroy this video game",
    "My presentation killed it at the conference",
    "This new phone is the bomb",
    "I'm bombing this math test, need help",
    "The concert was fire last night",
    "I'm gonna nail this performance",
    "That joke slayed me, so funny",
    
    # Everyday activities
    "I'm going to the grocery store",
    "Need to buy fertilizer for my garden",
    "Picking up my kids from school",
    "The doctor appointment is tomorrow",
    "I'm learning to code in Python",
    "Watching a documentary about history",
    "Going for a run in the park",
    "Making dinner for the family tonight",
    "Reading a great book this week",
    "Traveling to Turkey for vacation",
]

suspicious_examples = [
    # Ambiguous context
    "I'm going to kill this presentation at work",
    "Time to execute the business plan",
    "We need to target our competitors aggressively",
    "This deal is going to blow up the market",
    "I'm bombing this exam, so stressful",
    "Shoot your shot and take the risk",
    "Launch the attack on their pricing strategy",
    "We'll destroy them in the competition",
    "Eliminate the waste in our processes",
    "Strike while the iron is hot",
    
    # Gaming/sports
    "I'm going to snipe them from the tower",
    "Plant the bomb at site A",
    "Kill streak activated, I'm on fire",
    "Headshot, eliminated the entire team",
    "Assault the enemy base with full force",
    "Grenade out, clear the room",
    "Tactical nuke incoming",
    "Ambush them at the chokepoint",
    "I'm going to massacre them in this match",
    "Execute the flank maneuver now",
]

# Build the comprehensive dataset
dataset = []

# Add all base examples
for text in threat_examples:
    dataset.append((text, "threat"))
    
for text in safe_examples:
    dataset.append((text, "safe"))
    
for text in suspicious_examples:
    dataset.append((text, "suspicious"))

# Add variations to reach ~2000 examples (good balance)
variations_prefix = ["I heard that ", "Someone said ", "The plan is ", "They claim ", "Reports indicate "]
variations_suffix = [" right now", " immediately", " as planned", " without delay", " for the cause"]

for text, label in dataset[:100]:
    for prefix in variations_prefix[:2]:
        dataset.append((prefix + text.lower(), label))
    for suffix in variations_suffix[:2]:
        dataset.append((text + suffix, label))

print(f"Created {len(dataset)} intelligent examples")

with open("training_data.json", "w") as f:
    json.dump(dataset, f)

print("Smart dataset ready!")
print(f"Breakdown: ~{len(threat_examples)*5} threats, ~{len(safe_examples)*5} safe, ~{len(suspicious_examples)*5} suspicious")
