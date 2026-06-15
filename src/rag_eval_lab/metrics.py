from typing import List, Dict, Any
import statistics

def reciprocal_rank(expected_chunk_id: str, result_ids: List[str]) -> float:
    if not expected_chunk_id:
        return 0.0
    for i, cid in enumerate(result_ids, start=1):
        if cid == expected_chunk_id:
            return 1.0 / i
    return 0.0

def percentile(values: List[float], p: float) -> float:
    if not values:
        return 0.0
    vals = sorted(values)
    idx = min(len(vals)-1, int(round((len(vals)-1) * p)))
    return vals[idx]

def summarize_traces(traces: List[Dict[str, Any]]) -> Dict[str, Any]:
    n = len(traces) or 1
    rag_traces = [t for t in traces if t['expected_route'] == 'rag']
    route_acc = sum(t['expected_route'] == t['predicted_route'] for t in traces) / n
    reject_items = [t for t in traces if t['expected_route'] == 'reject']
    reject_acc = (sum(t['predicted_route'] == 'reject' for t in reject_items) / len(reject_items)) if reject_items else 0.0
    tool_items = [t for t in traces if t['expected_route'] == 'tool']
    tool_acc = (sum(t['predicted_route'] == 'tool' for t in tool_items) / len(tool_items)) if tool_items else 0.0
    denom = len(rag_traces) or 1
    latencies = [float(t.get('latency_ms') or 0.0) for t in traces]
    return {
        'num_queries': len(traces),
        'num_rag_queries': len(rag_traces),
        'route_accuracy': round(route_acc, 4),
        'tool_call_accuracy': round(tool_acc, 4),
        'reject_accuracy': round(reject_acc, 4),
        'hit@1': round(sum(t['hit_at_1'] for t in rag_traces) / denom, 4),
        'hit@3': round(sum(t['hit_at_3'] for t in rag_traces) / denom, 4),
        'hit@5': round(sum(t['hit_at_5'] for t in rag_traces) / denom, 4),
        'mrr': round(sum(t['reciprocal_rank'] for t in rag_traces) / denom, 4),
        'avg_latency_ms': round(sum(latencies) / len(latencies), 3) if latencies else 0.0,
        'p95_latency_ms': round(percentile(latencies, 0.95), 3) if latencies else 0.0,
        'bad_case_count': sum(1 for t in traces if t.get('bad_case_type')),
    }
