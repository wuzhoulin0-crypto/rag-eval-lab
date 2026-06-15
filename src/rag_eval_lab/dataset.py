from pathlib import Path
import csv, json
from typing import List
from .schema import Chunk, EvalItem

ROOT = Path(__file__).resolve().parents[2]

def load_chunks(path: str | Path = None) -> List[Chunk]:
    p = Path(path) if path else ROOT / 'data' / 'documents' / 'chunks.jsonl'
    chunks: List[Chunk] = []
    for line in p.read_text(encoding='utf-8').splitlines():
        if not line.strip():
            continue
        obj = json.loads(line)
        chunks.append(Chunk(**obj))
    return chunks

def load_eval_set(path: str | Path = None) -> List[EvalItem]:
    p = Path(path) if path else ROOT / 'data' / 'eval' / 'eval_set.csv'
    rows: List[EvalItem] = []
    with p.open('r', encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(EvalItem(
                query=row['query'],
                expected_chunk_id=row.get('expected_chunk_id',''),
                query_type=row.get('query_type',''),
                expected_route=row.get('expected_route','rag'),
                reference_answer=row.get('reference_answer',''),
            ))
    return rows

def dataset_stats(chunks: List[Chunk], eval_items: List[EvalItem]) -> dict:
    stats = {
        'num_chunks': len(chunks),
        'num_eval_items': len(eval_items),
        'routes': {},
        'query_types': {},
        'doc_types': {},
    }
    for e in eval_items:
        stats['routes'][e.expected_route] = stats['routes'].get(e.expected_route, 0) + 1
        stats['query_types'][e.query_type] = stats['query_types'].get(e.query_type, 0) + 1
    for c in chunks:
        stats['doc_types'][c.doc_type] = stats['doc_types'].get(c.doc_type, 0) + 1
    return stats
