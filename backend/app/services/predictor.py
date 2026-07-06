"""Service de prédiction utilisant le modèle ML."""

import os
import joblib
import numpy as np
from sqlalchemy.orm import Session

from app.models.schemas import Team, TeamStats


class PredictorService:
    """Service de prédiction des résultats de matchs."""

    def __init__(self):
        model_path = os.getenv("MODEL_PATH", "ia/models/model.pkl")
        self.model = None
        if os.path.exists(model_path):
            self.model = joblib.load(model_path)

    def _get_features(self, team: Team, db: Session) -> list:
        """Extraire les features d'une équipe."""
        stats = db.query(TeamStats).filter(TeamStats.team_id == team.id).first()

        ranking = team.fifa_ranking or 50
        matches = stats.matches_played if stats else 0
        wins = stats.wins if stats else 0
        draws = stats.draws if stats else 0
        losses = stats.losses if stats else 0
        goals_for = stats.goals_for if stats else 0
        goals_against = stats.goals_against if stats else 0

        win_rate = wins / max(matches, 1)
        goal_diff = goals_for - goals_against

        return [ranking, win_rate, goal_diff, goals_for, goals_against]

    def predict(self, home_team: Team, away_team: Team, db: Session) -> dict:
        """Prédire le résultat d'un match."""
        home_features = self._get_features(home_team, db)
        away_features = self._get_features(away_team, db)

        if self.model:
            # Utiliser le modèle ML entraîné
            features = np.array([home_features + away_features])
            probas = self.model.predict_proba(features)[0]
            home_win_prob = float(probas[0]) if len(probas) > 0 else 0.33
            draw_prob = float(probas[1]) if len(probas) > 1 else 0.33
            away_win_prob = float(probas[2]) if len(probas) > 2 else 0.33
        else:
            # Fallback : prédiction basée sur le classement FIFA
            home_rank = home_team.fifa_ranking or 50
            away_rank = away_team.fifa_ranking or 50
            rank_diff = away_rank - home_rank  # positif = avantage domicile

            # Formule simple basée sur la différence de classement
            base_home = 0.4 + (rank_diff * 0.005)
            base_away = 0.4 - (rank_diff * 0.005)
            base_draw = 0.2

            # Normaliser pour que la somme = 1
            total = base_home + base_draw + base_away
            home_win_prob = max(0.05, min(0.85, base_home / total))
            draw_prob = max(0.05, min(0.40, base_draw / total))
            away_win_prob = max(0.05, min(0.85, base_away / total))

            # Re-normaliser
            total = home_win_prob + draw_prob + away_win_prob
            home_win_prob /= total
            draw_prob /= total
            away_win_prob /= total

        # Déterminer le vainqueur prédit
        probs = {"home": home_win_prob, "draw": draw_prob, "away": away_win_prob}
        max_prob = max(probs.values())
        winner_key = max(probs, key=probs.get)

        if winner_key == "home":
            predicted_winner = home_team.name
        elif winner_key == "away":
            predicted_winner = away_team.name
        else:
            predicted_winner = "Match Nul"

        return {
            "home_win_prob": round(home_win_prob, 4),
            "draw_prob": round(draw_prob, 4),
            "away_win_prob": round(away_win_prob, 4),
            "predicted_winner": predicted_winner,
            "confidence": round(max_prob, 4),
        }
