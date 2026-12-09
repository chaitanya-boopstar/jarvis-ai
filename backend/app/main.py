from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="JARVIS AI")

# Development setup: allow the Codespaces frontend to contact this API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "assistant": "JARVIS",
        "status": "online",
        "message": "Hello! I am your personal AI assistant."
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/chat")
def chat(request: ChatRequest):
    message = request.message.strip()
    if not message:
        return {"reply": "Please type a message so I can help."}

    lower_message = message.lower()

    if any(word in lower_message for word in ["hello", "hi", "hey"]):
        reply = "Hello! JARVIS is online and ready to help."
    elif "your name" in lower_message or "who are you" in lower_message:
        reply = "I am JARVIS, your personal assistant."
    elif "time" in lower_message:
        reply = "I can help with time-related questions once my AI service is connected."
    elif "help" in lower_message:
        reply = "I am connected! You can send messages here. My advanced AI brain still needs to be connected."
    else:
        reply = (
            "I received your message: "
            + message
            + "\\n\\nMy chat connection is working. To understand and answer questions intelligently, "
              "I still need an AI model connected."
        )

    return {"reply": reply}
