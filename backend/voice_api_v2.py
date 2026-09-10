from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path
import tempfile, uuid
from auth_jwt import current_user
from core.orchestrator import GISAMOrchestrator
from providers.factory import optional_llm

router=APIRouter(prefix='/voice',tags=['voice-v2'])
TMP=Path(tempfile.gettempdir())/'gisam_voice'; TMP.mkdir(exist_ok=True)

@router.post('/transcribe-and-chat')
async def transcribe_and_chat(audio:UploadFile=File(...), user=Depends(current_user)):
    if audio.content_type not in {'audio/wav','audio/x-wav','audio/wave'}:
        raise HTTPException(415,'Por ahora se acepta WAV PCM mono 16-bit')
    user_id=user['id']; src=TMP/(uuid.uuid4().hex+'.wav'); out=TMP/(uuid.uuid4().hex+'.wav')
    src.write_bytes(await audio.read())
    try:
        from voice.stt import VoskSTT
        from voice.tts import Pyttsx3TTS
        brain=GISAMOrchestrator(llm=optional_llm())
        from voice.pipeline import VoicePipeline
        result=VoicePipeline(VoskSTT(),Pyttsx3TTS(),brain).process(user_id,str(src),str(out))
        return {'text':result['text'],'response':result['response'],'audio_url':f'/voice/audio/{out.name}'}
    except Exception:
        raise HTTPException(500, "No fue posible procesar el audio")
    finally:
        src.unlink(missing_ok=True)

@router.get('/audio/{name}')
def audio(name:str):
    p=TMP/name
    if p.parent != TMP or not p.is_file():
        raise HTTPException(404,'Audio no encontrado')
    return FileResponse(p,media_type='audio/wav')
