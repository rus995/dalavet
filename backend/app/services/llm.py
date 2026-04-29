"""
Заглушки сервисов LLM/STT/Vision.

На хакатоне (18-22 мая 2026) заменяются на реальные вызовы:
- AlemPlus LLM API для парсинга и Vet-AI RAG
- Whisper для STT (KZ/RU)
- AlemPlus Vision для photo-анализа
"""


async def parse_voice_report(
    audio: bytes,
    farm_id: str,
    worker_id: str,
    language_hint: str = "kz",
) -> dict:
    # TODO: 1) Whisper STT  2) LLM parse через task_ontology.yaml
    #       3) Anomaly detection через farmer_phrases_kz_ru.csv
    return {
        "transcript": "[stub] голосовое сообщение распознано",
        "task_type": "milking",
        "animals_affected": [5],
        "anomalies_detected": ["clots_in_milk"],
        "completeness": 0.85,
        "triggers_vet_ai": True,
    }


async def analyze_photo(
    image: bytes,
    farm_id: str,
    worker_id: str,
    task_context: str,
) -> dict:
    # TODO: 1) EXIF check  2) AlemPlus Vision  3) сравнение с cv_visual_cues
    return {
        "task_context": task_context,
        "score": 0.8,
        "issues": ["[stub] угол справа подметите ещё раз"],
        "accepted": True,
    }
