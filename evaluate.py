"""Gold-source retrieval evaluation; no LLM required. Run: python evaluate.py"""
import json, time
from pathlib import Path
from rag_common import build_chunks
from rag_app import retrieve
from bm25 import BM25

HOME=Path(__file__).resolve().parent
questions=json.loads((HOME/'evaluation_questions.json').read_text(encoding='utf8'))
chunks=build_chunks(HOME/'documents')
ranks=[]; details=[]
for item in questions:
    start=time.perf_counter()
    hits=retrieve(item['query'],chunks,top_k=3)
    elapsed=(time.perf_counter()-start)*1000
    expected=item['expected_source']
    rank=next((j for j,h in enumerate(hits,1) if h['source']==expected),None)
    ranks.append(rank)
    details.append({'question':item['query'],'gold_source':expected,'rank':rank,'top_sources':[h['source'] for h in hits],'ms':round(elapsed,1)})
    print(f"{item['query'][:57]:57} | rank={str(rank):>4} | top={hits[0]['source'] if hits else 'none'}")
count=len(questions)
metrics={'n':count,'hit_at_1':round(sum(rank==1 for rank in ranks)/count,3),
         'hit_at_3':round(sum(rank is not None for rank in ranks)/count,3),
         'mrr_at_3':round(sum(1/rank if rank else 0 for rank in ranks)/count,3),
         'mean_retrieval_ms':round(sum(row['ms'] for row in details)/count,1)}
print('RETRIEVAL METRICS:',json.dumps(metrics,indent=2))
(HOME/'evaluation_results.json').write_text(json.dumps({'metrics':metrics,'details':details},indent=2),encoding='utf8')
