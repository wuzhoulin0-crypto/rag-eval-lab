from rag_eval_lab.router import route_query

def test_router():
    assert route_query('PB300 现在有货吗？') == 'tool'
    assert route_query('今天天气怎么样？') == 'reject'
    assert route_query('PB100 支持快充吗？') == 'rag'
