# Sparse BM25 baseline — Tools & Techniques for Data Science

**Task 2 | Independent, public GitHub repository**

## Objective and system design
This is a *fully source-linked document question answering pipeline*. It processes nine original educational Markdown notes (and supports `.txt` and text-based `.pdf` additions). All notes are the same across both repositories for a controlled retrieval comparison.

Pipeline: documents → PDF/text extraction → whitespace cleanup → overlapping 130-word chunks (30-word overlap) → index → top-3 retrieval → evidence-constrained prompt → optional local Ollama answer with exact source IDs.

**Distinct retrieval method:** transparent Okapi BM25 ranks text chunks by keyword frequency, document frequency, and length. No dense semantic embeddings or neural ranker are used.

## Files
- `rag_app.py`: executable CLI for indexing, retrieving, prompting, and generating.
- `rag_common.py`: extraction/chunking, source IDs, grounded prompt, Ollama HTTP API.
- `bm25.py`: simple auditable BM25 implementation.
- `documents/`: 9 original educational notes (not third-party copied data).
- `evaluate.py`, `evaluation_questions.json`: ten labelled retrieval checks.
- `evaluation_results.json`: actual retrieval evaluation from the development environment; rerun to reproduce.
- `tests/`: automated unit tests.
- `requirements.txt`: Python dependencies.
- `index/` (ignored): rebuilt local index caches (never commit generated caches).

## Windows setup (PowerShell)
1. Install Python 3.11 (64-bit), and optionally install Ollama from https://ollama.com/download/windows
2. Open PowerShell inside this repository folder.
3. Run:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe evaluate.py
```

To demonstrate the full retrieval/indexing/prompt stages **without Ollama**:

```powershell
.\.venv\Scripts\python.exe rag_app.py --query "How do slicers affect Power BI KPIs?" --rebuild --retrieval-only
```

To produce an **actual language-model-generated answer** with locally running Ollama, first run:

```powershell
ollama pull gemma3:1b
```

Ensure Ollama is running, then execute:

```powershell
.\.venv\Scripts\python.exe rag_app.py --query "How do slicers affect Power BI KPIs?"
```

The second command calls `http://localhost:11434/api/generate` and prints `GENERATED RESPONSE`. **The `--retrieval-only` output is NOT an AI-generated answer.** You must run the Ollama command and capture a real screenshot to evidence the generation requirement.

## Assessment evidence to capture
1. Screenshot of `INDEX BUILT` with document and chunk counts.
2. Screenshot of top ranked retrieved chunk IDs/scores.
3. Screenshot of prompt preview proving retrieved text is passed to the generator.
4. Screenshot of actual Ollama `GENERATED RESPONSE`, with source citations checked against the documents.
5. Screenshot of passing unit tests and evaluation metrics.
6. Public GitHub URL for THIS repository, inserted into the final report PDF.

## Evaluation
`evaluate.py` runs 10 hand-labelled questions against the original notes. It measures Hit@1, Hit@3, MRR@3 and retrieval runtime. This is an **in-sample, small educational evaluation**, not an independent benchmark of real-world quality. Retrieval scores do not establish that the LLM answer is factually correct. Judge answers separately for source support and hallucinations.

## Caveats
Scanned PDFs require external OCR. Documents should be used only with permission; retrieved text is untrusted input. A small corpus may not reveal the advantages of dense retrieval. The model may hallucinate, so verify citations. Python environment and download requirements vary by machine.

## References
- Lewis et al. (2020), RAG: https://arxiv.org/abs/2005.11401
- Gao et al. (2023), RAG survey: https://arxiv.org/abs/2312.10997
- Cormack et al. (2009), RRF: https://doi.org/10.1145/1571941.1572114

## One-click Windows helper scripts

Double-click `01_RUN_RETRIEVAL_ONLY_WINDOWS.cmd` to install requirements, run tests, and demonstrate indexing/retrieval (no LLM). After installing and starting Ollama and pulling `gemma3:1b`, double-click `02_RUN_REAL_OLLAMA_GENERATION_WINDOWS.cmd` to generate an actual response. Capture screenshots from both console windows.
