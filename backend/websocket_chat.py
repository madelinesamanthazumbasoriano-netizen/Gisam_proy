from __future__ import annotations
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
import json

router = APIRouter(tags=['realtime'])

@router.websocket('/ws/chat')
async def chat_socket(ws: WebSocket):
    await ws.accept()
    try:
        while True:
            raw = await ws.receive_text()
            try:
                data = json.loads(raw)
            except json.JSONDecodeError:
                await ws.send_json({'type':'error','detail':'JSON inválido'})
                continue
            message = str(data.get('message','')).strip()
            user_id = str(data.get('user_id','')).strip()
            if not message or not user_id:
                await ws.send_json({'type':'error','detail':'user_id y message son obligatorios'})
                continue
            # El motor HTTP existente sigue siendo la fuente de verdad. Este canal
            # permite tiempo real sin duplicar la lógica de inferencia.
            from api import chat, ChatRequest
            result = chat(ChatRequest(user_id=user_id, message=message))
            await ws.send_json({'type':'assistant','data':result})
    except WebSocketDisconnect:
        return
