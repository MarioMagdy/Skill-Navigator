import uuid
from datetime import datetime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import Column, String, Integer, Float, DateTime, ForeignKey, Text
from sqlalchemy.types import JSON
from .db.session import db


class Session(db.Model):
    __tablename__ = 'sessions'
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    created_at = Column(DateTime, default=datetime.utcnow)
    age = Column(String)
    country = Column(String)
    education_level = Column(String)
    previous_major = Column(String)
    status = Column(String, default='started')
    notes = Column(JSON)


class Question(db.Model):
    __tablename__ = 'questions'
    id = Column(String, primary_key=True)
    section = Column(String, nullable=False)
    type = Column(String, nullable=False)
    text_en = Column(Text, nullable=False)
    text_ar = Column(Text)
    tags = Column(JSON, default=list)


class Answer(db.Model):
    __tablename__ = 'answers'
    id = Column(Integer, primary_key=True, autoincrement=True)
    session_id = Column(UUID(as_uuid=True), ForeignKey('sessions.id'), nullable=False)
    question_id = Column(String, ForeignKey('questions.id'), nullable=False)
    value = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)


class Game(db.Model):
    __tablename__ = 'games'
    id = Column(String, primary_key=True)
    title = Column(String, nullable=False)
    description = Column(Text)
    timer_seconds = Column(Integer, default=60)
    career_tags = Column(JSON, default=list)
    config_json = Column(JSON, default=dict)


class GameAttempt(db.Model):
    __tablename__ = 'game_attempts'
    id = Column(Integer, primary_key=True, autoincrement=True)
    session_id = Column(UUID(as_uuid=True), ForeignKey('sessions.id'), nullable=False)
    game_id = Column(String, ForeignKey('games.id'), nullable=False)
    performance_score = Column(Float)
    enjoyment_score = Column(Float)
    raw_data = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)


class Career(db.Model):
    __tablename__ = 'careers'
    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    cluster = Column(String)
    description = Column(Text)
    key_skills = Column(JSON, default=list)
    personality_target = Column(JSON, default=list)
    values_profile = Column(JSON, default=list)
    market_demand_weight = Column(Float, default=0.5)
    game_ids = Column(JSON, default=list)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class AnalysisResult(db.Model):
    __tablename__ = 'analysis_results'
    id = Column(Integer, primary_key=True, autoincrement=True)
    session_id = Column(UUID(as_uuid=True), ForeignKey('sessions.id'), nullable=False)
    user_profile_json = Column(JSON)
    user_scores_json = Column(JSON)
    ai_response_json = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)
