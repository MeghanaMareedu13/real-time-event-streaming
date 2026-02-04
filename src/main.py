import asyncio
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from pydantic import BaseModel

from src.connection_manager import ConnectionManager
from src.redis_client import listen_to_events
from src.publisher import publish_event


class EventPayload(BaseModel):
    message: str


app = FastAPI(title="Real-Time Event Streaming Platform")
manager = ConnectionManager()


@app.on_event("startup")
async def startup_event():
    asyncio.create_task(
        listen_to_events(manager.broadcast)
    )


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.post("/events")
async def publish_event_endpoint(payload: EventPayload):
    await publish_event(payload.message)
    return {"status": "published"}


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)
