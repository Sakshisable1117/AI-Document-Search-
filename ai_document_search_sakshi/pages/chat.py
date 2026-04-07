import reflex as rx
from backend.rag import get_rag_answer   # तुझं function नाव same ठेवा

class ChatState(rx.State):
    question: str = ""
    chat_history: list[tuple[str, str]] = []

    def get_answer(self):
        if self.question == "":
            return

        answer = get_rag_answer(self.question)

        self.chat_history.append((self.question, answer))
        self.question = ""


def chat():
    return rx.vstack(

        rx.heading("AI Chatbot"),

        # Chat history
        rx.foreach(
            ChatState.chat_history,
            lambda qa: rx.box(
                rx.text("Q: " + qa[0]),
                rx.text("A: " + qa[1]),
                border="1px solid gray",
                padding="10px",
                margin="5px"
            )
        ),

        # Input
        rx.input(
            value=ChatState.question,
            on_change=ChatState.set_question,
            placeholder="Ask your question..."
        ),

        # Button
        rx.button("Send", on_click=ChatState.get_answer),

        spacing="4",
        padding="20px"
    )