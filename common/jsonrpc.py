from __future__ import annotations
import asyncio, json, uuid
from typing import Any, Awaitable, Callable, Dict

JSONRPC_VERSION = "2.0"

class JSONRPCError(Exception):
    def __init__(self, code: int, message: str, data: Any = None):
        self.code = code; self.message = message; self.data = data
        super().__init__(message)

class Dispatcher:
    def __init__(self):
        self._methods: Dict[str, Callable[..., Awaitable[Any]]] = {}
    def method(self, name: str):
        def deco(fn):
            self._methods[name] = fn; return fn
        return deco
    async def dispatch(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        if payload.get("jsonrpc") != JSONRPC_VERSION:
            raise JSONRPCError(-32600, "Invalid Request: wrong jsonrpc version")
        method = payload.get("method"); params = payload.get("params", {}); req_id = payload.get("id")
        if method not in self._methods:
            return {"jsonrpc":JSONRPC_VERSION,"id":req_id,"error":{"code":-32601,"message":f"Method not found: {method}"}}
        try:
            if isinstance(params, dict):
                result = await self._methods[method](**params)
            else:
                result = await self._methods[method](*params)
            return {"jsonrpc":JSONRPC_VERSION,"id":req_id,"result":result}
        except JSONRPCError as e:
            return {"jsonrpc":JSONRPC_VERSION,"id":req_id,"error":{"code":e.code,"message":e.message,"data":e.data}}
        except Exception as e:
            return {"jsonrpc":JSONRPC_VERSION,"id":req_id,"error":{"code":-32603,"message":"Internal error","data":str(e)}}

async def rpc_request(send: Callable[[str], Awaitable[None]], method: str, params: Dict[str, Any]) -> str:
    req = {"jsonrpc":JSONRPC_VERSION, "id":str(uuid.uuid4()), "method":method, "params":params}
    await send(json.dumps(req)); return req["id"]
