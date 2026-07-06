"""Routes API pour les prédictions."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.database.connection import get_db
from app.models.schemas import Prediction, Team
from app.services.predictor import PredictorService

router = APIRouter()


class MatchPredictionRequest(BaseModel):
    home_team_id: int
    away_team_id: int


@router.get("/")
def get_predictions(db: Session = Depends(get_db)):
    """Récupérer toutes les prédictions."""
    predictions = db.query(Prediction).all()
    results = []
    for p in predictions:
        results.append({
            "id": p.id,
            "home_team": {
                "id": p.home_team.id,
                "name": p.home_team.name,
                "country_code": p.home_team.country_code,
            },
            "away_team": {
                "id": p.away_team.id,
                "name": p.away_team.name,
                "country_code": p.away_team.country_code,
            },
            "home_win_prob": p.home_win_prob,
            "draw_prob": p.draw_prob,
            "away_win_prob": p.away_win_prob,
            "predicted_winner": p.winner.name if p.winner else "Draw",
            "confidence": p.confidence,
            "stage": p.stage,
        })
    return results


@router.post("/match")
def predict_match(request: MatchPredictionRequest, db: Session = Depends(get_db)):
    """Prédire le résultat d'un match spécifique."""
    home_team = db.query(Team).filter(Team.id == request.home_team_id).first()
    away_team = db.query(Team).filter(Team.id == request.away_team_id).first()

    if not home_team or not away_team:
        raise HTTPException(status_code=404, detail="Équipe non trouvée")

    predictor = PredictorService()
    prediction = predictor.predict(home_team, away_team, db)

    return {
        "home_team": home_team.name,
        "away_team": away_team.name,
        "home_win_prob": prediction["home_win_prob"],
        "draw_prob": prediction["draw_prob"],
        "away_win_prob": prediction["away_win_prob"],
        "predicted_winner": prediction["predicted_winner"],
        "confidence": prediction["confidence"],
    }
