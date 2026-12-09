from fastapi import FastAPI

app = FastAPI(title="JARVIS AI")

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
