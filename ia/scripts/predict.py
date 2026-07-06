"""
Script de prédiction - Génère les pronostics pour les matchs de la WC 2026.
"""

import joblib
import numpy as np
import pandas as pd
import os
import json

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_DIR = os.path.join(BASE_DIR, "models")
DATA_DIR = os.path.join(BASE_DIR, "data")


def load_model():
    """Charger le modèle entraîné."""
    model_path = os.path.join(MODEL_DIR, "model.pkl")
    if not os.path.exists(model_path):
        print("⚠️  Modèle non trouvé. Lancez d'abord l'entraînement.")
        return None
    return joblib.load(model_path)


def predict_match(model, home_rank, away_rank, home_goals_avg=1.5, away_goals_avg=1.0):
    """Prédire un match individuel."""
    features = np.array([[
        home_rank,
        away_rank,
        away_rank - home_rank,
        home_rank / away_rank,
        home_goals_avg,
        away_goals_avg,
    ]])

    probas = model.predict_proba(features)[0]

    # Mapper les probabilités
    result = {
        "home_win_prob": round(float(probas[0]), 4),
        "draw_prob": round(float(probas[1]), 4),
        "away_win_prob": round(float(probas[2]), 4),
    }

    max_prob = max(result.values())
    if result["home_win_prob"] == max_prob:
        result["prediction"] = "Home Win"
    elif result["away_win_prob"] == max_prob:
        result["prediction"] = "Away Win"
    else:
        result["prediction"] = "Draw"

    result["confidence"] = round(max_prob, 4)
    return result


def generate_group_predictions(model):
    """Générer les prédictions pour la phase de groupes."""
    rankings = pd.read_csv(os.path.join(DATA_DIR, "fifa_rankings.csv"))

    # Créer des groupes simulés (8 groupes de 4)
    teams = rankings.head(32).to_dict("records") if len(rankings) >= 32 else rankings.to_dict("records")

    predictions = []
    # Prédire chaque combinaison de matchs
    for i in range(0, len(teams) - 1, 4):
        group_teams = teams[i:i+4]
        group_letter = chr(65 + i // 4)

        for j in range(len(group_teams)):
            for k in range(j + 1, len(group_teams)):
                home = group_teams[j]
                away = group_teams[k]

                result = predict_match(
                    model,
                    home["rank"],
                    away["rank"],
                )

                predictions.append({
                    "group": group_letter,
                    "home_team": home["team"],
                    "away_team": away["team"],
                    "home_rank": home["rank"],
                    "away_rank": away["rank"],
                    **result,
                })

    return predictions


if __name__ == "__main__":
    print("🏆 Génération des pronostics - Coupe du Monde 2026")
    print("=" * 60)

    model = load_model()
    if model is None:
        exit(1)

    predictions = generate_group_predictions(model)

    # Afficher les résultats
    print(f"\n📊 {len(predictions)} pronostics générés\n")

    current_group = ""
    for p in predictions:
        if p["group"] != current_group:
            current_group = p["group"]
            print(f"\n--- Groupe {current_group} ---")

        winner_emoji = "🏠" if p["prediction"] == "Home Win" else ("✈️" if p["prediction"] == "Away Win" else "🤝")
        print(f"  {p['home_team']:15s} vs {p['away_team']:15s} → {winner_emoji} {p['prediction']} ({p['confidence']:.0%})")

    # Sauvegarder en JSON
    output_path = os.path.join(DATA_DIR, "predictions.json")
    with open(output_path, "w") as f:
        json.dump(predictions, f, indent=2)
    print(f"\n💾 Prédictions sauvegardées : {output_path}")
