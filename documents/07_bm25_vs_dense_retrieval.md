# BM25, Dense Retrieval, and Hybrid RAG

BM25 is a lexical ranking method that scores a document using query-term matches, term rarity, and document length. It works well when exact keywords and technical identifiers appear in both the question and the relevant text. It does not directly model semantic similarity between different words, so a paraphrased query can miss a relevant chunk.

Dense retrieval encodes text and queries as numeric embeddings. Similarity, often cosine similarity, retrieves passages with related meaning even when their words differ. Embedding models may be slower and require model downloads, and semantic retrieval may overlook exact identifiers or specialized terminology.

Hybrid retrieval combines lexical and dense evidence. Reciprocal Rank Fusion is one technique: it adds a reciprocal score from each ranked result list so items supported by multiple retrievers can move upward. Hybrid RAG can improve robustness but requires additional computation and careful evaluation. Always inspect actual retrieved passages before trusting the generated answer.
