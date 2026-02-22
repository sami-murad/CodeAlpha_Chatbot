import json
import random
import nltk
from nltk.tokenize import word_tokenize
import os

# Ensure required NLTK resources
for resource in ['punkt', 'punkt_tab']:
    try:
        nltk.data.find(f'tokenizers/{resource}')
    except LookupError:
        nltk.download(resource)

# Load intents.json safely
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INTENTS_PATH = os.path.join(BASE_DIR, "intents.json")

with open(INTENTS_PATH, "r") as file:
    data = json.load(file)

def get_response(user_input):
    if not user_input:
        return "Please type a message."

    user_words = word_tokenize(user_input.lower())

    for intent in data["intents"]:
        for pattern in intent["patterns"]:
            pattern_words = word_tokenize(pattern.lower())
            if any(word in user_words for word in pattern_words):
                return random.choice(intent["responses"])

    return "Sorry, I didn’t understand that."