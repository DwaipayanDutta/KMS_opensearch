
@echo off
call bootstrap.bat

start cmd /k "call venv\Scripts\activate && uvicorn app.api.main:app --reload"
timeout /t 5 >nul
start cmd /k "call venv\Scripts\activate && streamlit run streamlit_app/app.py"
