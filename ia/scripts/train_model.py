"""
Script d'entraînement du modèle de prédiction.
Algorithme : Random Forest Classifier
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
MODEL_DIR = os.path.join(BASE_DIR, "models")


def load_data():
    """Charger les données préparées."""
    matches_path = os.path.join(DATA_DIR, "match_history.csv")

    if not os.path.exists(matches_path):
        print("⚠️  Données non trouvées. Lancez d'abord le scraper.")
        print("   python ia/scripts/scraper.py")
        return None

    df = pd.read_csv(matches_path)
    print(f"📊 Données chargées : {len(df)} matchs")
    return df


def prepare_features(df):
    """Préparer les features pour le modèle ML."""
    features = pd.DataFrame()

    # Features basées sur les classements
    features["home_rank"] = df["home_rank"]
    features["away_rank"] = df["away_rank"]
    features["rank_diff"] = df["away_rank"] - df["home_rank"]
    features["rank_ratio"] = df["home_rank"] / df["away_rank"]

    # Features de score
    features["home_goals_avg"] = df["home_score"]
    features["away_goals_avg"] = df["away_score"]

    # Target : 0 = Home Win, 1 = Draw, 2 = Away Win
    target = df["result"].map({"H": 0, "D": 1, "A": 2})

    return features, target


def train_model(X, y):
    """Entraîner le modèle Random Forest."""
    # Split train/test
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    print(f"\n🔧 Entraînement du modèle...")
    print(f"   Train: {len(X_train)} matchs")
    print(f"   Test:  {len(X_test)} matchs")

    # Modèle Random Forest
    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        class_weight="balanced",
    )

    # Entraînement
    model.fit(X_train, y_train)

    # Évaluation
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)

    print(f"\n📈 Résultats:")
    print(f"   Accuracy: {accuracy:.2%}")
    print(f"\n   Classification Report:")
    print(classification_report(y_test, y_pred, target_names=["Home Win", "Draw", "Away Win"]))

    # Cross-validation
    cv_scores = cross_val_score(model, X, y, cv=5, scoring="accuracy")
    print(f"\n   Cross-validation (5-fold): {cv_scores.mean():.2%} (+/- {cv_scores.std():.2%})")

    # Feature importance
    print(f"\n   Feature Importance:")
    for name, importance in sorted(
        zip(X.columns, model.feature_importances_), key=lambda x: x[1], reverse=True
    ):
        print(f"     {name}: {importance:.4f}")

    return model, accuracy


def save_model(model, accuracy):
    """Sauvegarder le modèle entraîné."""
    os.makedirs(MODEL_DIR, exist_ok=True)
    model_path = os.path.join(MODEL_DIR, "model.pkl")
    joblib.dump(model, model_path)
    print(f"\n💾 Modèle sauvegardé : {model_path}")
    print(f"   Accuracy: {accuracy:.2%}")

    # Sauvegarder les métadonnées
    metadata = {
        "accuracy": accuracy,
        "algorithm": "RandomForestClassifier",
        "n_estimators": 100,
        "version": "1.0.0",
    }
    metadata_path = os.path.join(MODEL_DIR, "metadata.json")
    import json
    with open(metadata_path, "w") as f:
        json.dump(metadata, f, indent=2)


if __name__ == "__main__":
    print("🏆 Entraînement du modèle - Pronostics Coupe du Monde 2026")
    print("=" * 60)

    # Charger les données
    df = load_data()
    if df is None:
        exit(1)

    # Préparer les features
    X, y = prepare_features(df)
    print(f"\n📊 Features: {X.shape[1]} colonnes")
    print(f"   Distribution des résultats:")
    print(f"     Home Win: {(y == 0).sum()} ({(y == 0).mean():.1%})")
    print(f"     Draw:     {(y == 1).sum()} ({(y == 1).mean():.1%})")
    print(f"     Away Win: {(y == 2).sum()} ({(y == 2).mean():.1%})")

    # Entraîner
    model, accuracy = train_model(X, y)

    # Sauvegarder
    save_model(model, accuracy)

    print("\n✅ Entraînement terminé avec succès !")
