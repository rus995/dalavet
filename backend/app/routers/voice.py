from fastapi import APIRouter, File, Form, UploadFile
from pydantic import BaseModel

from app.services.llm import parse_voice_report

router = APIRouter(prefix="/voice", tags=["voice"])


class VoiceParseResult(BaseModel):
    transcript: str
    task_type: str | None
    animals_affected: list[int]
    anomalies_detected: list[str]
    completeness: float
    triggers_vet_ai: bool


@router.post("", response_model=VoiceParseResult)
async def parse_voice(
    audio: UploadFile = File(...),
    farm_id: str = Form(...),
    worker_id: str = Form(...),
    language_hint: str = Form("kz"),
):
    audio_bytes = await audio.read()
    result = await parse_voice_report(
        audio=audio_bytes,
        farm_id=farm_id,
        worker_id=worker_id,
        language_hint=language_hint,
    )
    return VoiceParseResult(**result)
