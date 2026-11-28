@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (
 echo Please first run 01_RUN_RETRIEVAL_ONLY_WINDOWS.cmd
 pause
 exit /b 1
)
echo You must have Ollama installed and running, and must first pull gemma3:1b.
echo Example: ollama pull gemma3:1b
echo Running ACTUAL LLM generation now...
.venv\Scripts\python.exe rag_app.py --query "How do slicers affect Power BI KPIs?"
if errorlevel 1 (
 echo Failed. Start Ollama and run: ollama pull gemma3:1b
) else (
 echo Take an actual screenshot showing GENERATED RESPONSE and source IDs.
)
pause
