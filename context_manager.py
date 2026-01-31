class ContextManager:
    def __init__(self):
        self.last_intent = None
        self.awaiting_confirmation = False

    def set_intent(self, intent):
        self.last_intent = intent
        self.awaiting_confirmation = False

    def ask_for_confirmation(self):
        self.awaiting_confirmation = True

    def confirm_intent(self):
        self.awaiting_confirmation = False

    def clear_context(self):
        self.last_intent = None
        self.awaiting_confirmation = False
