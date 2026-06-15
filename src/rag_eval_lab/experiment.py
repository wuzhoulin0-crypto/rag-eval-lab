import json, time, uuid
from pathlib import Path
from typing import List, Dict, Any
from .dataset import load_chunks, load_eval_set
from .router import route_query
from .retrievers.hybrid import HybridRetriever
from .metrics import reciprocal_rank, summarize_traces
from .badcase import classify_bad_case, render_bad_cases_markdown

ROOT = Path(__file__).resolve().parents[2]
STRATEGIES = {
    'bm25': {'strategy': 'bm25', 'rerank': False},
    'tfidf': {'strategy': 'tfidf', 'rerank': False},
    'hybrid_rrf': {'strategy': 'hybrid_rrf', 'rerank': False},
    'hybrid_rrf_rerank': {'strategy': 'hybrid_rrf', 'rerank': True},
}

def run_experiment(strategy_name: str = 'hybrid_rrf_rerank', top_k: int = 5, save: bool = True) -> Dict[str, Any]:
    chunks = load_chunks()
    eval_items = load_eval_set()
    cfg = STRATEGIES[strategy_name]
    retriever = HybridRetriever(chunks, strategy=cfg['strategy'], rerank=cfg['rerank'])
    traces: List[Dict[str, Any]] = []
    for item in eval_items:
        start = time.perf_counter()
        predicted_route = route_query(item.query)
        results = []
        if predicted_route == 'rag':
            results = retriever.search(item.query, top_k=top_k)
        latency_ms = (time.perf_counter() - start) * 1000
        ids = [r.chunk.chunk_id for r in results]
        rr = reciprocal_rank(item.expected_chunk_id, ids)
        trace = {
            'query': item.query,
            'expected_chunk_id': item.expected_chunk_id,
            'query_type': item.query_type,
            'expected_route': item.expected_route,
            'predicted_route': predicted_route,
            'strategy': strategy_name,
            'latency_ms': round(latency_ms, 3),
            'top_results': [
                {
                    'rank': r.rank,
                    'chunk_id': r.chunk.chunk_id,
                    'title': r.chunk.title,
                    'source': r.chunk.source,
                    'doc_type': r.chunk.doc_type,
                    'score': r.score,
                    'strategy': r.strategy,
                } for r in results
            ],
            'hit_at_1': item.expected_chunk_id in ids[:1] if item.expected_route == 'rag' else False,
            'hit_at_3': item.expected_chunk_id in ids[:3] if item.expected_route == 'rag' else False,
            'hit_at_5': item.expected_chunk_id in ids[:5] if item.expected_route == 'rag' else False,
            'reciprocal_rank': rr,
        }
        trace['bad_case_type'] = classify_bad_case(trace)
        traces.append(trace)
    summary = summarize_traces(traces)
    exp = {
        'experiment_id': str(uuid.uuid4())[:8],
        'strategy': strategy_name,
        'top_k': top_k,
        'config': cfg,
        'summary': summary,
        'traces': traces,
    }
    if save:
        (ROOT / 'experiments').mkdir(exist_ok=True)
        (ROOT / 'outputs' / 'traces').mkdir(parents=True, exist_ok=True)
        (ROOT / 'outputs').mkdir(exist_ok=True)
        out = ROOT / 'experiments' / f'exp_{strategy_name}.json'
        out.write_text(json.dumps(exp, ensure_ascii=False, indent=2), encoding='utf-8')
        (ROOT / 'outputs' / 'traces' / f'{strategy_name}_traces.json').write_text(json.dumps(traces, ensure_ascii=False, indent=2), encoding='utf-8')
        (ROOT / 'outputs' / f'bad_cases_{strategy_name}.md').write_text(render_bad_cases_markdown(strategy_name, traces), encoding='utf-8')
    return exp

def run_all(top_k: int = 5) -> List[Dict[str, Any]]:
    return [run_experiment(name, top_k=top_k, save=True) for name in STRATEGIES]
