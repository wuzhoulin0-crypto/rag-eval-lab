from rag_eval_lab.dataset import load_chunks
from rag_eval_lab.retrievers.hybrid import HybridRetriever

def test_search_returns_results():
    chunks = load_chunks()
    r = HybridRetriever(chunks, strategy='hybrid_rrf', rerank=True)
    results = r.search('PB100 支持 20W 快充吗？', top_k=5)
    assert len(results) == 5
    assert any(x.chunk.chunk_id == 'faq_pb100_fastcharge' for x in results)
