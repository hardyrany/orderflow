# ai-service

OrderFlow AI Service (Python / FastAPI).

## Run locally

```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -e ".[dev]"
pytest
uvicorn app.main:app --port 8090
