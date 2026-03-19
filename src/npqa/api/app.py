import os
from pathlib import Path

import pandas as pd
from fastapi import FastAPI, HTTPException

from npqa.models.schemas import QARequest, QAResponse
from npqa.training.intent_classifier import IntentClassifier
from npqa.kg.neo4j_store import Neo4jStore
from npqa.qa.pipeline import run_qa

app = FastAPI(title="neo4j-power-qa-system", version="1.0.0")
_intent = IntentClassifier()
_store = None


@app.on_event("startup")
def startup():
    global _store
    # intent warmup
    corpus = Path("data/processed/kg_qa.csv")
    if corpus.exists():
        df = pd.read_csv(corpus)
        if len(df) > 0:
            _intent.fit(df["text"].astype(str).tolist(), df["intent"].astype(str).tolist())

    uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    user = os.getenv("NEO4J_USER", "neo4j")
    pwd = os.getenv("NEO4J_PASSWORD", "neo4j")
    _store = Neo4jStore(uri, user, pwd)


@app.on_event("shutdown")
def shutdown():
    if _store is not None:
        _store.close()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/qa", response_model=QAResponse)
def qa(req: QARequest):
    if _store is None:
        raise HTTPException(status_code=500, detail="neo4j store not ready")
    out = run_qa(req.query, _intent, _store)
    return QAResponse(intent=out["intent"], entities=out["entities"], answer=out["answer"])
