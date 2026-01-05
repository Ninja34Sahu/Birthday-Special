from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import random

app = FastAPI()

# This block allows the browser (frontend) to talk to this python script
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, you'd specify the exact domain
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- YOUR DATABASE OF LOVE ---
# Customize these! Add inside jokes, memories, or reasons you love her.
messages = [
    "You are my favorite notification.",
    "I love your laugh more than my morning coffee.",
    "Distance means so little when you mean so much.",
    "You're the CSS to my HTML (you make everything look good).",
    "Remember that time we [Insert Memory]? I smile every time I think of it.",
    "I am counting down the days/hours/seconds until I see you.",
    "You are smarter than you give yourself credit for.",
    "Error 404: Someone better than you not found.",
]

@app.get("/")
def read_root():
    return {"instruction": "Go to /quote to get a message!"}

@app.get("/quote")
def get_love_note():
    """Returns a random message from the list."""
    return {
        "message": random.choice(messages),
        "author": "Your Boyfriend"
    }