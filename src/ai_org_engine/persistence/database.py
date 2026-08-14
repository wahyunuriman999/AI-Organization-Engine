# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

"""
Database module for AI Organization Engine.
"""

from typing import Optional
from sqlalchemy import create_engine, Engine
from sqlalchemy.orm import sessionmaker, Session
from ai_org_engine.persistence.models import Base

def get_engine(database_url: str) -> Engine:
    """Creates a SQLAlchemy engine from a database URL."""
    # Add sqlite specific arguments if needed
    connect_args = {}
    if database_url.startswith("sqlite"):
        connect_args = {"check_same_thread": False}
        
    engine = create_engine(
        database_url,
        echo=False,
        connect_args=connect_args
    )
    return engine

def get_session_factory(engine: Engine) -> sessionmaker:
    """Returns a session factory for the given engine."""
    return sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db(engine: Engine) -> None:
    """Creates all tables defined in models."""
    Base.metadata.create_all(bind=engine)
