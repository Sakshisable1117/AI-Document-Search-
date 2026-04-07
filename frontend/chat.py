import reflex as rx
from state.chat_state import ChatState
from components.navbar import navbar

def chat():
    return rx.container(
        navbar(),

        rx.heading("Chat with your Documents 📄"),

        # 🔹 Chat History
        rx.foreach(
            ChatState.history,
            lambda chat: rx.box(
                rx.text("Q: " + chat["question"]),
                rx.text("A: " + chat["answer"]),
                padding="10px",
                border="1px solid gray",
                margin="5px"
            )
        ),

        # 🔹 Input Box
        rx.input(
            placeholder="Ask your question...",
            value=ChatState.question,
            on_change=ChatState.set_question
        ),

        # 🔹 Button
        rx.button(
            "Ask",
            on_click=ChatState.ask
        )
    )