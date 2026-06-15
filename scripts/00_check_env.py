import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from rag_eval_lab.dataset import load_chunks, load_eval_set, dataset_stats

print('Python:', sys.version)
print('Project root:', ROOT)
required = ['README.md', 'requirements-py313.txt', 'data/documents/chunks.jsonl', 'data/eval/eval_set.csv', 'src/rag_eval_lab']
for item in required:
    print('[OK]' if (ROOT/item).exists() else '[MISS]', item)
chunks = load_chunks()
eval_items = load_eval_set()
print('Dataset stats:', dataset_stats(chunks, eval_items))
