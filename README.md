conda deactivate
uv venv 
source .venv/bin/activate
uv add -r requirements.txt

streamlit run streamlit_app.py

uvicorn main:app --reload --port 8000