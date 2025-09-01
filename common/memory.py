from __future__ import annotations
from typing import Optional, Dict, Any, List
from datetime import datetime
from sqlalchemy import create_engine, Column, String, Integer, JSON, DateTime, select
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class AgentMemory(Base):
    __tablename__ = "agent_memory"
    id = Column(Integer, primary_key=True)
    agent_id = Column(String, index=True)
    lead_id = Column(String, index=True, nullable=True)
    scope = Column(String)
    key = Column(String, index=True)
    value = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)

class ConversationContext(Base):
    __tablename__ = "conversation_context"
    id = Column(Integer, primary_key=True)
    conversation_id = Column(String, index=True, unique=True)
    lead_id = Column(String, index=True)
    campaign_id = Column(String, index=True)
    state = Column(JSON)
    updated_at = Column(DateTime, default=datetime.utcnow, index=True)

def init_db(url: str = "sqlite:///./memory.db"):
    engine = create_engine(url, echo=False, future=True)
    Base.metadata.create_all(engine)
    return sessionmaker(bind=engine, autoflush=False, autocommit=False)

def write_memory(Session, agent_id: str, scope: str, key: str, value: Dict[str, Any], lead_id: Optional[str] = None):
    with Session() as s:
        rec = AgentMemory(agent_id=agent_id, scope=scope, key=key, value=value, lead_id=lead_id)
        s.add(rec); s.commit()
        return {"id": rec.id, "created_at": rec.created_at.isoformat()}

def read_memory(Session, agent_id: str, scope: Optional[str] = None, lead_id: Optional[str] = None, key: Optional[str] = None):
    with Session() as s:
        stmt = select(AgentMemory).where(AgentMemory.agent_id==agent_id)
        if scope: stmt = stmt.where(AgentMemory.scope==scope)
        if lead_id: stmt = stmt.where(AgentMemory.lead_id==lead_id)
        if key: stmt = stmt.where(AgentMemory.key==key)
        return [
            {"id": row.id, "agent_id": row.agent_id, "scope": row.scope,
             "key": row.key, "value": row.value, "lead_id": row.lead_id,
             "created_at": row.created_at.isoformat()}
            for row in s.execute(stmt).scalars()
        ]
