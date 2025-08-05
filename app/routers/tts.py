from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from app.services.tts_service import create_text, read_text, update_text, delete_text, speak_text, generate_speech

router = APIRouter(prefix="/tts", tags=["TTS"])

@router.post("/create")
async def create(text: str):
    try:
        create_text(text)
        return {"message": "Text has been created"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/read")
async def read(text_id: int):
    try:
        text = read_text(text_id)
        return {"text": text}
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.put("/update")
async def update(text_id: int, new_text: str):
    try:
        update_text(text_id, new_text)
        return {"message": "Text has been updated"}
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/delete")
async def delete(text_id: int):
    try:
        delete_text(text_id)
        return {"message": "Text has been deleted"}
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.get("/speak")
async def speak(text: str):
    try:
        speak_text(text)
        return {"message": "Text has been spoken"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/generate")
async def generate(text: str):
    try:
        file_path = generate_speech(text)
        return FileResponse(file_path)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))