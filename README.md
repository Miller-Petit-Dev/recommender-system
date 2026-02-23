# Recommender System

Content-Based Recommendation API built with FastAPI.

## Overview
Production-style recommender using cosine similarity.

## Architecture
- FastAPI API layer
- Core similarity engine
- JSON dataset
- CI workflow

See docs/ARCHITECTURE.md

## Run Locally

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open: http://127.0.0.1:8000/docs

## Endpoint

GET /recommend/{item_id}
