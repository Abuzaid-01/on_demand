from fastapi import APIRouter
from pydantic import BaseModel
from app.orchestrator.review_flow import run_review_flow

router = APIRouter()

class ReviewRequest(BaseModel):
    review_text: str

@router.post("/review")
def submit_review(data: dict):
    result = run_review_flow(data)
    return result
