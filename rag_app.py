"""Naive RAG baseline: document chunks -> BM25 -> Ollama grounding."""
import argparse
from pathlib import Path
from rag_common import build_chunks, save_chunks, load_chunks, make_prompt, ask_ollama
from bm25 import BM25, ranked

HOME=Path(__file__).resolve().parent

def retrieve(query: str, chunks: list[dict], top_k: int=3) -> list[dict]:
    scores=BM25([x['text'] for x in chunks]).scores(query)
    return [{**chunks[i], 'score':round(scores[i],4)} for i in ranked(scores)[:top_k] if scores[i]>0]

def main():
    ap=argparse.ArgumentParser(description='Baseline BM25 Retrieval-Augmented Generation')
    ap.add_argument('--query',required=True)
    ap.add_argument('--top-k',type=int,default=3)
    ap.add_argument('--model',default='gemma3:1b')
    ap.add_argument('--rebuild',action='store_true')
    ap.add_argument('--retrieval-only',action='store_true',help='Show evidence and prompt without contacting a model')
    args=ap.parse_args()
    index_dir=HOME/'index'
    if args.rebuild or not (index_dir/'chunks.json').exists():
        chunks=build_chunks(HOME/'documents')
        save_chunks(index_dir,chunks)
        print(f'INDEX BUILT: {len(chunks)} chunks from {len(set(c["source"] for c in chunks))} documents')
    else:
        chunks=load_chunks(index_dir)
    hits=retrieve(args.query,chunks,args.top_k)
    print(f'RETRIEVAL: {len(hits)} relevant chunks using lexical BM25')
    for rank,hit in enumerate(hits,1):
        print(f'  {rank}. {hit["id"]} (BM25 {hit["score"]:.4f})')
        print('     '+hit['text'][:200]+'...')
    if not hits:
        print('ANSWER: The documents do not contain enough matching information.')
        return
    prompt=make_prompt(args.query,hits)
    if args.retrieval_only:
        print('\nGENERATIVE PROMPT PREVIEW (no model called):\n'+prompt)
    else:
        print('\nGENERATED RESPONSE:\n'+ask_ollama(prompt,args.model))

if __name__=='__main__': main()
