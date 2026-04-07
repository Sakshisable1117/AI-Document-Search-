import reflex as rx

class AppState(rx.State):
    question: str = ""
    answer: str = ""

    def ask_ai(self):
        if self.question == "":
            self.answer = "Please ask a question."
        else:
            self.answer = f"You asked: {self.question}"