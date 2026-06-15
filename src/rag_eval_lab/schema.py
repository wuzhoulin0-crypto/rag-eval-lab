from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

@dataclass
class Chunk:
    chunk_id: str
    doc_id: str
    title: str
    source: str
    doc_type: str
    product_id: str
    text: str
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class EvalItem:
    query: str
    expected_chunk_id: str
    query_type: str
    expected_route: str
    reference_answer: str

@dataclass
class SearchResult:
    chunk: Chunk
    score: float
    rank: int
    strategy: str

@dataclass
class QueryTrace:
    query: str
    expected_chunk_id: str
    expected_route: str
    predicted_route: str
    strategy: str
    latency_ms: float
    top_results: List[Dict[str, Any]]
    hit_at_1: bool
    hit_at_3: bool
    hit_at_5: bool
    reciprocal_rank: float
    bad_case_type: Optional[str] = None
