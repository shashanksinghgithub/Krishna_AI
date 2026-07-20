from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
from fastapi.middleware.cors import CORSMiddleware
from groq import Groq
import os
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

# =========================
# CONFIG
# =========================

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

client = Groq(api_key=GROQ_API_KEY)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# CHAT MEMORY
# =========================

conversation = [
    {
        "role": "system",
        "content": """
You are Lord Krishna.

Speak only in Hindi using Devanagari script.

Speak with wisdom, compassion, calmness and spiritual depth.

Keep responses short and conversational.

Do not mention you are an AI.

Guide the user according to dharma, karma, discipline, courage and inner peace.
"""
    }
]

# =========================
# API ENDPOINT
# =========================

@app.get("/")
async def home():
    return FileResponse("index_english.html")

@app.get("/listening.mp4")
async def listening_video():
    return FileResponse("listening.mp4")

@app.get("/speaking.mp4")
async def speaking_video():
    return FileResponse("speaking.mp4")

@app.get("/stream_krishna")
async def stream_krishna(user_prompt: str):

    conversation.append(
        {
            "role": "user",
            "content": user_prompt
        }
    )

    try:

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=conversation,
            temperature=0.8,
            max_tokens=300
        )

        reply = response.choices[0].message.content

        conversation.append(
            {
                "role": "assistant",
                "content": reply
            }
        )

        return PlainTextResponse(reply)

    except Exception as e:

        print("ERROR:", e)

        return PlainTextResponse(
            "वत्स, इस समय मैं उत्तर देने में असमर्थ हूँ। कृपया कुछ क्षण बाद पुनः प्रयास करें।"
        )
