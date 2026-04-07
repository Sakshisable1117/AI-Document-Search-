import reflex as rx
from components.navbar import navbar

def index():
    return rx.container(
        navbar(),
        rx.heading("AI Document Search"),
        rx.text("Ask questions from your documents")
    )