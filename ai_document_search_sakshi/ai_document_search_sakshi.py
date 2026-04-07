import os
import reflex as rx
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


class AppState(rx.State):
    question: str = ""
    answer: str = ""

    async def ask_ai(self):
        if self.question.strip() == "":
            self.answer = "Please ask a question."
            return
        
        try:
            # 🔥 client function आत बनव (IMPORTANT)
            client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant."},
                    {"role": "user", "content": self.question},
                ],
            )

            self.answer = response.choices[0].message.content

        except Exception as e:
            self.answer = f"Error: {str(e)}"


def index():
    return rx.center(
        rx.vstack(
            rx.heading("📄 AI Document Search", size="8"),

            rx.input(
                placeholder="Ask something...",
                value=AppState.question,
                on_change=AppState.set_question,
                width="100%",
            ),

            rx.button(
                "Ask AI",
                on_click=AppState.ask_ai,
                width="100%",
            ),

            rx.divider(),
            rx.text(AppState.answer),
            spacing="4",
            width="50%",
        ),
        height="100vh",
    )

app = rx.App()
app.add_page(index)