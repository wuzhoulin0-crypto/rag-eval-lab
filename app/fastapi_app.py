from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))

from fastapi import FastAPI
from pydantic import BaseModel
from rag_eval_lab.experiment import run_experiment, STRATEGIES
from rag_eval_lab.dataset import load_chunks
from rag_eval_lab.retrievers.hybrid import HybridRetriever

app = FastAPI(title='RAG Evaluation Lab API')

class ExperimentRequest(BaseModel):
    strategy: str = 'hybrid_rrf_rerank'
    top_k: int = 5

class QueryRequest(BaseModel):
    query: str
    strategy: str = 'hybrid_rrf_rerank'
    top_k: int = 5

@app.get('/health')
def health():
    return {'status': 'ok', 'project': 'rag-eval-lab'}

@app.post('/experiments/run')
def run(req: ExperimentRequest):
    return run_experiment(req.strategy, top_k=req.top_k, save=True)['summary']

@app.post('/query/search')
def search(req: QueryRequest):
    chunks = load_chunks()
    cfg = STRATEGIES[req.strategy]
    retriever = HybridRetriever(chunks, strategy=cfg['strategy'], rerank=cfg['rerank'])
    results = retriever.search(req.query, top_k=req.top_k)
    return [{'rank': r.rank, 'chunk_id': r.chunk.chunk_id, 'title': r.chunk.title, 'score': r.score, 'source': r.chunk.source} for r in results]
