from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List
import uvicorn
import model   # our helper module

app = FastAPI(title="PiHex KB Q&A")

class AskRequest(BaseModel):
    question: str = Field(..., min_length=3)

@app.post("/ask", response_model=model.AnswerPayload)
def ask(req: AskRequest):
    """
    Receives a question and returns a structured answer
    that **always** validates against answer_schema.json.
    """
    answer, category, confidence, sources = model.answer_question(req.question)
    return model.AnswerPayload(
        answer=answer,
        category=category,
        confidence=confidence,
        sources=sources
    )

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)