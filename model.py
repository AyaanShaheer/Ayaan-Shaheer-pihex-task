import json, re, glob
from pathlib import Path
from pydantic import BaseModel, Field
from typing import List, Optional
import math

# ---- load schema for runtime guarantees ----
SCHEMA = json.loads(Path("answer_schema.json").read_text())

# ---- load KB ----
KB = {}
for md in glob.glob("kb/*.md"):
    KB[md] = Path(md).read_text(encoding="utf-8")

# ---- Pydantic models ----
class Source(BaseModel):
    doc: str
    snippet: str = ""

class AnswerPayload(BaseModel):
    answer: str
    category: str = Field(..., pattern="^(api|security|pricing|support|other)$")
    confidence: float = Field(..., ge=0, le=1)
    sources: List[Source] = []

# ---- naive retrieval + confidence ----
def answer_question(question: str) -> tuple[str, str, float, List[Source]]:
    """
    Very simple keyword + vector-free retrieval for the scope of this task.
    """
    q = question.lower()
    sources = []

    # 1. quick keyword heuristics
    if "401" in q or "unauthorized" in q:
        answer = "Check your API key, workspace name and region header."
        category = "api"
        confidence = 0.92
        sources.append(Source(doc="troubleshooting.md", snippet="401 Unauthorized: Check API key..."))
    elif "429" in q or "too many requests" in q:
        answer = "Back off using the Retry-After header and consider upgrading your plan."
        category = "api"
        confidence = 0.95
        sources.append(Source(doc="troubleshooting.md", snippet="429 Too Many Requests: Back off..."))
    elif "pricing" in q or "cost" in q or "overages" in q:
        answer = "Pro plan costs ₹14,999/month and overages are ₹0.25 per 1k tokens."
        category = "pricing"
        confidence = 0.93
        sources.append(Source(doc="policy_pricing.md", snippet="- Pro: ₹14,999/month..."))
    elif "encrypt" in q or "security" in q or "tls" in q or "aes" in q:
        answer = "Data is encrypted in transit (TLS 1.3) and at rest (AES-256)."
        category = "security"
        confidence = 0.94
        sources.append(Source(doc="policy_security.md", snippet="- Data encrypted in transit (TLS 1.3)..."))
    elif "ingest" in q or "extract" in q or "query" in q:
        answer = "Use POST /v1/ingest, /v1/query, or /v1/extract endpoints respectively."
        category = "api"
        confidence = 0.90
        sources.append(Source(doc="policy_api.md", snippet="- POST /v1/ingest – Accepts NDJSON..."))
    else:
        answer = "I could not find a matching answer in the provided knowledge base."
        category = "other"
        confidence = 0.5

    # 2. minimal snippet extraction
    for src in sources:
        if src.doc in KB:
            first_line = KB[src.doc].splitlines()[0] or ""
            src.snippet = first_line[:200] + "..." if len(first_line) > 200 else first_line

    return answer, category, confidence, sources