import asyncio, json
import websockets
from typing import Dict, Any

class AgentBase:
    def __init__(self, role: str, ws_url: str = "ws://localhost:8081/ws"):
        self.role = role
        self.ws_url = f"{ws_url}/{role}"
    async def start(self):
        async for ws in websockets.connect(self.ws_url, ping_interval=None):
            try:
                print(f"[{self.role}] connected to MCP")
                while True:
                    msg = await ws.recv()
                    await self.on_message(ws, json.loads(msg))
            except Exception as e:
                print(f"[{self.role}] error: {e}, retrying…")
                await asyncio.sleep(2)
    async def on_message(self, ws, message: Dict[str, Any]):
        if message.get("type") == "handoff":
            await self.on_handoff(ws, message["context"])
        elif message.get("type") == "event":
            await self.on_event(ws, message["event"])
    async def on_handoff(self, ws, context: Dict[str, Any]): pass
    async def on_event(self, ws, event: Dict[str, Any]): pass
