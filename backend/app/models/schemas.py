"""Modèles SQLAlchemy pour la base de données."""

from sqlalchemy import Column, Integer, String, Float, Date, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.connection import Base


class Team(Base):
    __tablename__ = "teams"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    country_code = Column(String(3), nullable=False)
    fifa_ranking = Column(Integer)
    confederation = Column(String(20))
    group_stage = Column(String(5))
    flag_url = Column(String(255))
    created_at = Column(DateTime, server_default=func.now())

    stats = relationship("TeamStats", back_populates="team", uselist=False)


class TeamStats(Base):
    __tablename__ = "team_stats"

    id = Column(Integer, primary_key=True, index=True)
    team_id = Column(Integer, ForeignKey("teams.id", ondelete="CASCADE"))
    matches_played = Column(Integer, default=0)
    wins = Column(Integer, default=0)
    draws = Column(Integer, default=0)
    losses = Column(Integer, default=0)
    goals_for = Column(Integer, default=0)
    goals_against = Column(Integer, default=0)
    clean_sheets = Column(Integer, default=0)
    form_last_5 = Column(String(5), default="")
    updated_at = Column(DateTime, server_default=func.now())

    team = relationship("Team", back_populates="stats")


class Match(Base):
    __tablename__ = "matches"

    id = Column(Integer, primary_key=True, index=True)
    home_team_id = Column(Integer, ForeignKey("teams.id"))
    away_team_id = Column(Integer, ForeignKey("teams.id"))
    home_score = Column(Integer)
    away_score = Column(Integer)
    match_date = Column(Date, nullable=False)
    competition = Column(String(100))
    stage = Column(String(50))
    venue = Column(String(200))
    created_at = Column(DateTime, server_default=func.now())

    home_team = relationship("Team", foreign_keys=[home_team_id])
    away_team = relationship("Team", foreign_keys=[away_team_id])


class Prediction(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)
    home_team_id = Column(Integer, ForeignKey("teams.id"))
    away_team_id = Column(Integer, ForeignKey("teams.id"))
    predicted_winner = Column(Integer, ForeignKey("teams.id"), nullable=True)
    home_win_prob = Column(Float)
    draw_prob = Column(Float)
    away_win_prob = Column(Float)
    confidence = Column(Float)
    model_version = Column(String(50))
    stage = Column(String(50))
    created_at = Column(DateTime, server_default=func.now())

    home_team = relationship("Team", foreign_keys=[home_team_id])
    away_team = relationship("Team", foreign_keys=[away_team_id])
    winner = relationship("Team", foreign_keys=[predicted_winner])
