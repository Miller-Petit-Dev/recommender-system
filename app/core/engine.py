import json
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "items.json"

with open(DATA_PATH) as f:
    ITEMS = json.load(f)

FEATURES = np.array([item["features"] for item in ITEMS])

def recommend(item_id: int, top_k: int = 3):
    idx = next((i for i, item in enumerate(ITEMS) if item["id"] == item_id), None)
    if idx is None:
        return None

    sims = cosine_similarity([FEATURES[idx]], FEATURES)[0]
    ranked = sims.argsort()[::-1][1:top_k+1]

    return [
        {
            "id": ITEMS[i]["id"],
            "name": ITEMS[i]["name"],
            "score": float(sims[i])
        }
        for i in ranked
    ]