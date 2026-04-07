import reflex as rx
from frontend.components.home import home
from frontend.chat import chat

app = rx.App()

app.add_page(home, route="/")
app.add_page(chat, route="/chat")

import reflex as rx
from frontend.components.home import home
from frontend.chat import chat


