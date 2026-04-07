import reflex as rx
from pages.index import index
from pages.chat import chat

app = rx.App()

app.add_page(index, route="/")
app.add_page(chat, route="/chat")