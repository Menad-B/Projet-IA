"""Routes API pour les équipes."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database.connection import get_db
from app.models.schemas import Team, TeamStats

router = APIRouter()


@router.get("/")
def get_teams(db: Session = Depends(get_db)):
    """Récupérer toutes les équipes."""
    teams = db.query(Team).order_by(Team.fifa_ranking).all()
    return [
        {
            "id": t.id,
            "name": t.name,
            "country_code": t.country_code,
            "fifa_ranking": t.fifa_ranking,
            "confederation": t.confederation,
            "group_stage": t.group_stage,
        }
        for t in teams
    ]


@router.get("/{team_id}")
def get_team(team_id: int, db: Session = Depends(get_db)):
    """Récupérer les détails d'une équipe."""
    team = db.query(Team).filter(Team.id == team_id).first()
    if not team:
        raise HTTPException(status_code=404, detail="Équipe non trouvée")

    stats = db.query(TeamStats).filter(TeamStats.team_id == team_id).first()

    return {
        "id": team.id,
        "name": team.name,
        "country_code": team.country_code,
        "fifa_ranking": team.fifa_ranking,
        "confederation": team.confederation,
        "group_stage": team.group_stage,
        "stats": {
            "matches_played": stats.matches_played if stats else 0,
            "wins": stats.wins if stats else 0,
            "draws": stats.draws if stats else 0,
            "losses": stats.losses if stats else 0,
            "goals_for": stats.goals_for if stats else 0,
            "goals_against": stats.goals_against if stats else 0,
            "form_last_5": stats.form_last_5 if stats else "",
        } if stats else None,
    }
