# File: AI_Document_Search/.states/app_state.py
from reflex import State

class AppState(State):
    question: str = ""
    answer: str = ""

    def ask_ai(self):
        if self.question == "":
            self.answer = "Please ask a question."
        else:
            
            self.answer = f"You asked: {self.question}"