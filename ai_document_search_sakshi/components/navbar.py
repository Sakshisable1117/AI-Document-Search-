import reflex as rx

def navbar():
    return rx.box(
        rx.text("AI Document Search", font_size="20px"),
        padding="10px",
        bg="lightblue"
    )