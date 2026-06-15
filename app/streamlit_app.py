from pathlib import Path
import sys, json
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))

import streamlit as st
from rag_eval_lab.experiment import run_experiment, STRATEGIES
from rag_eval_lab.dataset import load_eval_set
from rag_eval_lab.retrievers.hybrid import HybridRetriever
from rag_eval_lab.dataset import load_chunks

st.set_page_config(page_title='RAG Evaluation Lab', layout='wide')
st.title('RAG Evaluation Lab · 自动化评测与检索优化平台')
st.caption('BM25 / TF-IDF / Hybrid RRF / Rerank · Hit@K · MRR · Bad Case Analysis')

with st.sidebar:
    st.header('实验配置')
    strategy = st.selectbox('检索策略', list(STRATEGIES.keys()), index=3)
    top_k = st.slider('Top K', min_value=1, max_value=10, value=5)
    run_btn = st.button('Run Experiment', type='primary')

if run_btn:
    exp = run_experiment(strategy, top_k=top_k, save=True)
    st.session_state['exp'] = exp
else:
    default = ROOT / 'experiments' / 'exp_hybrid_rrf_rerank.json'
    if default.exists() and 'exp' not in st.session_state:
        st.session_state['exp'] = json.loads(default.read_text(encoding='utf-8'))

if 'exp' in st.session_state:
    exp = st.session_state['exp']
    st.subheader('实验结果')
    cols = st.columns(8)
    for col, key in zip(cols, ['num_queries','hit@1','hit@3','hit@5','mrr','route_accuracy','reject_accuracy','p95_latency_ms']):
        col.metric(key, exp['summary'].get(key))
    st.markdown('### 指标详情')
    st.json(exp['summary'])

    bad_cases = [t for t in exp['traces'] if t.get('bad_case_type')]
    st.markdown('### Bad Cases')
    st.write(f'共 {len(bad_cases)} 条 bad case。')
    for t in bad_cases[:10]:
        with st.expander(f"{t['bad_case_type']} · {t['query']}"):
            st.write('Expected route:', t['expected_route'], 'Predicted route:', t['predicted_route'])
            st.write('Expected chunk:', t['expected_chunk_id'])
            st.dataframe(t['top_results'], use_container_width=True)

st.divider()
st.subheader('单条 Query 检索分析')
eval_items = load_eval_set()
q = st.selectbox('选择测试问题', [e.query for e in eval_items])
inspect_strategy = st.selectbox('单条检索策略', list(STRATEGIES.keys()), key='inspect_strategy', index=3)
if st.button('Inspect Query'):
    chunks = load_chunks()
    cfg = STRATEGIES[inspect_strategy]
    retriever = HybridRetriever(chunks, strategy=cfg['strategy'], rerank=cfg['rerank'])
    results = retriever.search(q, top_k=5)
    item = next(e for e in eval_items if e.query == q)
    st.write('Expected route:', item.expected_route, 'Expected chunk:', item.expected_chunk_id)
    st.dataframe([{'rank': r.rank, 'chunk_id': r.chunk.chunk_id, 'title': r.chunk.title, 'score': r.score, 'source': r.chunk.source} for r in results], use_container_width=True)
