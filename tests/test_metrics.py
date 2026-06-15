from rag_eval_lab.metrics import reciprocal_rank

def test_reciprocal_rank():
    assert reciprocal_rank('a', ['a','b']) == 1.0
    assert reciprocal_rank('b', ['a','b']) == 0.5
    assert reciprocal_rank('x', ['a','b']) == 0.0
