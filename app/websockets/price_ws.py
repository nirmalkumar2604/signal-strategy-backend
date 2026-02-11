import asyncio
import random
from fastapi import WebSocket


async def price_ws(websocket: WebSocket):
    await websocket.accept()

    price = 100.0
    try:
        while True:
            price += random.uniform(-1, 1)
            await websocket.send_json(
                {"symbol": "NIFTY", "price": round(price, 2)}
            )
            await asyncio.sleep(1)
    except Exception:
        await websocket.close()