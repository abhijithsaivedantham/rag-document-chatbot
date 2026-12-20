from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Define a data schema for request bodies
class AskRequest(BaseModel):
    question: str
    k: int = 4

# GET endpoint (health check)
@app.get("/health")
def health():
    return {"status": "ok"}

# POST endpoint with request body validation
@app.post("/ask")
def ask(body: AskRequest):
    if not body.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty")
    return {"answer": f"You asked: {body.question}"}