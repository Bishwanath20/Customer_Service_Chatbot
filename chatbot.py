import json
from utils import preprocess, calculate_score
from context_manager import ContextManager

with open("intents.json") as file:
    intents = json.load(file)
context = ContextManager()
def get_best_intent(user_input):
    words = preprocess(user_input)
    best_intent = None
    highest_score = 0
    for intent_name, intent_data in intents.items():
        score = calculate_score(words, intent_data["keywords"])
        if score > highest_score:
            highest_score = score
            best_intent = intent_name

    return best_intent, highest_score

print("Customer Service Chatbot")
print("Type 'exit' to end the chat\n")
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Bot: Thank you for contacting us. Goodbye!")
        break

    if context.awaiting_confirmation and user_input.lower() in ["yes", "yeah", "yep"]:
        intent = context.last_intent
        print("Bot:", intents[intent]["response"])
        context.confirm_intent()
        continue
    intent, score = get_best_intent(user_input)

    if intent is None or score == 0:
        print("Bot: I want to make sure I help you correctly. Could you please clarify?")
        context.ask_for_confirmation()
        continue

    if intent == "human_support":
        print("Bot:", intents[intent]["response"])
        context.clear_context()
        continue
    context.set_intent(intent)
    print("Bot:", intents[intent]["response"])
