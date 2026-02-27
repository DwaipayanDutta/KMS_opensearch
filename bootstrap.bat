
@echo off
python -m venv venv
call venv\Scripts\activate
pip install -e .
pip install streamlit uvicorn
pause
