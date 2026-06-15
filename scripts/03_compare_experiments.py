import sys, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from rag_eval_lab.report import save_summary

results = []
for p in sorted((ROOT / 'experiments').glob('exp_*.json')):
    results.append(json.loads(p.read_text(encoding='utf-8')))
if not results:
    raise SystemExit('No experiments found. Run scripts/02_run_experiment.py first.')
save_summary(results)
print('Comparison saved:', ROOT / 'outputs' / 'comparison_report.html')
print('Chart saved:', ROOT / 'outputs' / 'charts' / 'strategy_comparison.svg')
