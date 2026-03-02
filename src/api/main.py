"""FastAPI application for gov-rag-eval."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(
    title="gov-rag-eval",
    description="RAG evaluation framework for government documents",
    version="0.1.0",
)


class EvalRequest(BaseModel):
    """Evaluation request payload."""

    query: str = Field(..., min_length=1, max_length=2000)
    department_id: str = Field(..., min_length=1)
    top_k: int = Field(default=5, ge=1, le=50)


class EvalResponse(BaseModel):
    """Evaluation response payload."""

    answer: str
    sources: list[str]
    pii_redacted: bool


@app.get("/health")
def health() -> dict[str, str]:
    """Health check endpoint."""
    return {"status": "ok"}


@app.post("/evaluate", response_model=EvalResponse)
def evaluate(req: EvalRequest) -> EvalResponse:
    """Evaluate a query against the RAG pipeline."""
    from src.retrieval.engine import RetrievalEngine
    from src.privacy.redactor import PiiRedactor

    redactor = PiiRedactor()
    clean_query = redactor.redact(req.query)

    engine = RetrievalEngine()
    docs = engine.search(clean_query, top_k=req.top_k)

    answer = f"Answer for department {req.department_id}: {clean_query}"
    return EvalResponse(
        answer=answer,
        sources=[d["id"] for d in docs],
        pii_redacted=clean_query != req.query,
    )
