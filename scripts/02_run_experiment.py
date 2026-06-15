import sys, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from rag_eval_lab.experiment import run_all
from rag_eval_lab.report import save_summary

results = run_all(top_k=5)
save_summary(results)
for exp in results:
    print(exp['strategy'], json.dumps(exp['summary'], ensure_ascii=False, indent=2))
print('Saved experiments to:', ROOT / 'experiments')
print('Saved outputs to:', ROOT / 'outputs')
