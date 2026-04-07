import reflex as rx

# Simple test page
def index():
    return rx.text("Hrllo")
app = rx.App()
app.add_page(index)
