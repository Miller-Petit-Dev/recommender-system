from fastapi import APIRouter, HTTPException
from app.core.engine import recommend

router = APIRouter()

@router.get("/recommend/{item_id}")
def get_recommendations(item_id: int, top_k: int = 3):
    results = recommend(item_id, top_k)
    if results is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"recommendations": results}