import asyncio
from fastapi import WebSocket
from app.core.strategy_registry import strategy_registry


async def pnl_ws(websocket: WebSocket):
    await websocket.accept()

    try:
        while True:
            data = strategy_registry.list_all()
            await websocket.send_json(data)
            await asyncio.sleep(2)
    except Exception:
        await websocket.close()