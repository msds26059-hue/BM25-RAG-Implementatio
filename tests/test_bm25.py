import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from bm25 import BM25
from rag_common import build_chunks, make_prompt

class BM25Tests(unittest.TestCase):
    def test_exact_match_is_ranked(self):
        scores=BM25(['SQL joins combine database tables','Bayes formula uses a prior']).scores('SQL join tables')
        self.assertGreater(scores[0],scores[1])
    def test_corpus_and_prompt(self):
        corpus=build_chunks(Path(__file__).resolve().parents[1]/'documents')
        self.assertGreaterEqual(len(corpus),9)
        self.assertIn('[SOURCE:',make_prompt('What is SQL?',corpus[:1]))

if __name__=='__main__': unittest.main()
