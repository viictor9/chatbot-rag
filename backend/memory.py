class ConversationMemory:

    def __init__(self):
        self.history = []

    def add(self, question, answer):
        self.history.append((question, answer))

    def get_context(self):

        context = ""

        for q, a in self.history[-3:]:
            context += f"User: {q}\nAssistant: {a}\n"

        return context