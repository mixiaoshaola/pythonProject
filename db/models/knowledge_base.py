
from sqlalchemy import Column, Integer, String, Text, DateTime,JSON
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class KnowledgeBase(Base):
    __tablename__ = "knowledge_base"

    langchain_id = Column(String, primary_key=True, autoincrement=True)

    title = Column(String(255), nullable=False)

    category = Column(String(50), index=True)  # SOP / RULE / SAFETY / ROUTE

    content = Column(Text, nullable=False)

    source = Column(String(255))

    version = Column(String(20))

    metadata = Column(JSON)

    created_at = Column(DateTime, default=datetime.utcnow)

    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)