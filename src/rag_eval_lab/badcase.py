from typing import Dict, Any, List

def classify_bad_case(trace: Dict[str, Any]) -> str | None:
    if trace['expected_route'] != trace['predicted_route']:
        if trace['expected_route'] == 'reject':
            return 'false_accept_should_reject'
        if trace['predicted_route'] == 'reject':
            return 'false_reject'
        return 'wrong_route'
    if trace['expected_route'] != 'rag':
        return None
    if trace['hit_at_5']:
        if not trace['hit_at_3']:
            return 'correct_chunk_rank_too_low'
        return None
    return 'correct_chunk_not_retrieved'

def render_bad_cases_markdown(experiment_name: str, traces: List[Dict[str, Any]]) -> str:
    cases = [t for t in traces if t.get('bad_case_type')]
    lines = [f'# Bad Cases - {experiment_name}', '', f'Total bad cases: {len(cases)}', '']
    for i, t in enumerate(cases, start=1):
        lines.extend([
            f'## {i}. {t["bad_case_type"]}',
            f'- Query: `{t["query"]}`',
            f'- Expected route: `{t["expected_route"]}` / Predicted route: `{t["predicted_route"]}`',
            f'- Expected chunk: `{t["expected_chunk_id"]}`',
            '- Top results:',
        ])
        for r in t.get('top_results', [])[:5]:
            lines.append(f'  - `{r["rank"]}` `{r["chunk_id"]}` score={r["score"]} title={r["title"]}')
        lines.append('')
    return '\n'.join(lines)
