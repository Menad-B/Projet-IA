"""Routes API pour les statistiques globales."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database.connection import get_db
from app.models.schemas import Team, Match, Prediction

router = APIRouter()


@router.get("/")
def get_stats(db: Session = Depends(get_db)):
    """Récupérer les statistiques globales."""
    total_teams = db.query(func.count(Team.id)).scalar()
    total_matches = db.query(func.count(Match.id)).scalar()
    total_predictions = db.query(func.count(Prediction.id)).scalar()

    return {
        "total_teams": total_teams,
        "total_matches": total_matches,
        "total_predictions": total_predictions,
        "model_version": "1.0.0",
        "model_accuracy": 0.65,
    }
