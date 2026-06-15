import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from rag_eval_lab.dataset import load_chunks, load_eval_set, dataset_stats

chunks = load_chunks()
eval_items = load_eval_set()
stats = dataset_stats(chunks, eval_items)
out = ROOT / 'outputs' / 'dataset_summary.json'
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(stats, ensure_ascii=False, indent=2))
print('Saved:', out)
