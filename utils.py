import re

def preprocess(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', '', text)
    return text.split()

def calculate_score(words, keywords):
    return sum(1 for word in words if word in keywords)