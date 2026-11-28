@echo off
cd /d "%~dp0"
echo [1/4] Creating a Python 3.11 virtual environment, if missing...
if not exist .venv\Scripts\python.exe py -3.11 -m venv .venv
if errorlevel 1 goto failed
echo [2/4] Installing dependencies...
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto failed
echo [3/4] Running unit tests...
.venv\Scripts\python.exe -m unittest discover -s tests -v
if errorlevel 1 goto failed
echo [4/4] Verifying indexing, retrieval and prompt construction (NO language model used)...
.venv\Scripts\python.exe rag_app.py --rebuild --retrieval-only --query "How do slicers affect Power BI KPIs?"
if errorlevel 1 goto failed
echo SUCCESS. Retrieval-only proof verified. Run 02_RUN_REAL_OLLAMA_GENERATION_WINDOWS.cmd for genuine LLM generation.
pause
exit /b 0
:failed
echo ERROR. See details above. Check Python 3.11, internet for dependency installation, and README.
pause
exit /b 1
