from fastapi import APIRouter, File, Form, UploadFile
from pydantic import BaseModel

from app.services.llm import analyze_photo

router = APIRouter(prefix="/photo", tags=["photo"])


class PhotoAnalysisResult(BaseModel):
    task_context: str
    score: float  # 0..1, насколько работа соответствует ожиданию
    issues: list[str]
    accepted: bool


@router.post("", response_model=PhotoAnalysisResult)
async def analyze(
    image: UploadFile = File(...),
    farm_id: str = Form(...),
    worker_id: str = Form(...),
    task_context: str = Form(...),  # "уборка сарая" / "вакцинация" / ...
):
    image_bytes = await image.read()
    result = await analyze_photo(
        image=image_bytes,
        farm_id=farm_id,
        worker_id=worker_id,
        task_context=task_context,
    )
    return PhotoAnalysisResult(**result)
