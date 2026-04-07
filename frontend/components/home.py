import reflex as rx

def home():
    return rx.center(
        rx.vstack(
            rx.heading("AI Document Search", size="9"),
            rx.text("Welcome to your chatbot"),
            rx.link("Go to Chat", href="/chat"),
            spacing="4"
        ),
        height="100vh"
    )