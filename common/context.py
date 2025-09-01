from pydantic import BaseModel, Field
from typing import List, Dict, Any

class Message(BaseModel):
    role: str
    text: str

class MemoryRef(BaseModel):
    scope: str
    keys: List[str] = []

class ContextEnvelope(BaseModel):
    trace_id: str
    conversation_id: str
    lead_id: str
    campaign_id: str
    role_from: str
    role_to: str
    last_messages: List[Message] = []
    memory_refs: List[MemoryRef] = []
    timestamp: str  # ISO8601
    extra: Dict[str, Any] = Field(default_factory=dict)
