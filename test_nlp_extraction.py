import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

print("Testing why noun phrases aren't extracting...")
print()

from textblob import TextBlob

# Test various inputs
test_sentences = [
    "We will attack the embassy at midnight",
    "I have the fertilizer and diesel ready",
    "The quick brown fox jumps over the lazy dog",
    "The secret agents are planning the operation"
]

for sent in test_sentences:
    blob = TextBlob(sent)
    print(f"Input: '{sent}'")
    print(f"  Noun Phrases: {list(blob.noun_phrases)}")
    print(f"  Tags: {blob.tags[:5]}...")  # Show first 5 tags
    print()

print("Diagnosis: If noun_phrases are empty, TextBlob might need retrained or different approach")
