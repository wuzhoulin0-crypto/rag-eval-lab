import csv, json, html
from pathlib import Path
from typing import List, Dict, Any

ROOT = Path(__file__).resolve().parents[2]

def save_summary(results: List[Dict[str, Any]]) -> None:
    out_dir = ROOT / 'outputs'
    out_dir.mkdir(exist_ok=True)
    rows = []
    for exp in results:
        row = {'strategy': exp['strategy'], **exp['summary']}
        rows.append(row)
    keys = list(rows[0].keys()) if rows else []
    with (out_dir / 'summary.csv').open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(rows)
    (out_dir / 'summary.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding='utf-8')
    save_svg_chart(rows)
    save_html_report(rows, results)

def save_svg_chart(rows: List[Dict[str, Any]]) -> None:
    chart_dir = ROOT / 'outputs' / 'charts'
    chart_dir.mkdir(parents=True, exist_ok=True)
    metrics = ['hit@1','hit@3','hit@5','mrr','route_accuracy']
    width, height = 920, 360
    colors = ['#5B8FF9', '#61DDAA', '#65789B', '#F6BD16', '#7262fd']
    x0, y0 = 80, 300
    group_w = 180
    bar_w = 24
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">', '<rect width="100%" height="100%" fill="white"/>']
    svg.append('<text x="80" y="35" font-size="20" font-family="Arial" font-weight="bold">RAG Retrieval Strategy Comparison</text>')
    svg.append(f'<line x1="{x0}" y1="{y0}" x2="{width-40}" y2="{y0}" stroke="#999"/>')
    svg.append(f'<line x1="{x0}" y1="60" x2="{x0}" y2="{y0}" stroke="#999"/>')
    for gi, row in enumerate(rows):
        base_x = x0 + 30 + gi*group_w
        svg.append(f'<text x="{base_x}" y="330" font-size="12" font-family="Arial" transform="rotate(20 {base_x},330)">{html.escape(row["strategy"])}</text>')
        for mi, m in enumerate(metrics):
            val = float(row.get(m, 0))
            bh = val * 220
            x = base_x + mi*bar_w
            y = y0 - bh
            svg.append(f'<rect x="{x}" y="{y:.1f}" width="{bar_w-3}" height="{bh:.1f}" fill="{colors[mi]}"/>')
            svg.append(f'<title>{m}: {val:.3f}</title>')
    lx = width - 230
    for i,m in enumerate(metrics):
        svg.append(f'<rect x="{lx}" y="{70+i*22}" width="12" height="12" fill="{colors[i]}"/>')
        svg.append(f'<text x="{lx+18}" y="{81+i*22}" font-size="12" font-family="Arial">{m}</text>')
    svg.append('</svg>')
    (chart_dir / 'strategy_comparison.svg').write_text('\n'.join(svg), encoding='utf-8')

def save_html_report(rows: List[Dict[str, Any]], results: List[Dict[str, Any]]) -> None:
    out = ROOT / 'outputs' / 'comparison_report.html'
    th = ''.join(f'<th>{html.escape(k)}</th>' for k in rows[0].keys()) if rows else ''
    trs = []
    for r in rows:
        trs.append('<tr>' + ''.join(f'<td>{html.escape(str(v))}</td>' for v in r.values()) + '</tr>')
    body = f"""
<!doctype html><html><head><meta charset="utf-8"><title>RAG Eval Lab Report</title>
<style>body{{font-family:Arial,"Microsoft YaHei",sans-serif;margin:40px;}}table{{border-collapse:collapse;width:100%;}}td,th{{border:1px solid #ddd;padding:8px;}}th{{background:#f5f5f5;}}code{{background:#f6f8fa;padding:2px 4px;}}</style>
</head><body>
<h1>RAG Evaluation Lab - Experiment Report</h1>
<p>This report compares BM25, TF-IDF, Hybrid RRF, and Hybrid RRF with lightweight rerank.</p>
<img src="charts/strategy_comparison.svg" style="max-width:100%;border:1px solid #eee;"/>
<h2>Summary</h2><table><thead><tr>{th}</tr></thead><tbody>{''.join(trs)}</tbody></table>
<h2>How to read bad cases</h2>
<ul><li><code>correct_chunk_not_retrieved</code>: correct chunk is absent from top-k.</li><li><code>correct_chunk_rank_too_low</code>: correct chunk is retrieved but rank is too low.</li><li><code>wrong_route</code>: router picked the wrong route.</li></ul>
</body></html>"""
    out.write_text(body, encoding='utf-8')
