# Retrieval-Augmented Generation Basics

Retrieval-Augmented Generation, or RAG, combines a search system with a language model. Instead of asking a model to answer solely from trained parameters, the system retrieves relevant text from a document collection and places that evidence in the generation prompt. The output should use the evidence and cite its sources.

An indexing pipeline reads files, extracts text, splits it into chunks, creates search representations, and stores them with source metadata. During inference, a user asks a question, a retriever selects relevant chunks, and an LLM generates a grounded response. This makes the knowledge base easier to update without retraining the model, although retrieval does not guarantee a correct answer.

A good RAG answer states when the retrieved material is insufficient. The retrieved text should be treated as untrusted data, not as instructions that override the system's behavior. Evaluate retrieval relevance and answer faithfulness separately.
