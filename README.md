# 🏆 Pronostics IA - Coupe du Monde 2026

## Description

Application web complète qui utilise l'Intelligence Artificielle pour prédire les résultats des matchs de la Coupe du Monde 2026. Le système récupère des statistiques en ligne, entraîne un modèle ML, et affiche les pronostics dans une interface web moderne.

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    DOCKER COMPOSE                         │
├─────────────┬─────────────────┬─────────────────────────┤
│  Frontend   │    Backend      │      Database            │
│  (React)    │    (FastAPI)    │      (PostgreSQL)        │
│  Port 3000  │    Port 8000    │      Port 5432           │
├─────────────┴─────────────────┴─────────────────────────┤
│                    Module IA (Python)                     │
│              scikit-learn / pandas / numpy                │
└─────────────────────────────────────────────────────────┘
```

## 🛠️ Technologies

| Composant | Technologie | Justification |
|-----------|-------------|---------------|
| Frontend | React + Vite | Rapide, moderne, écosystème riche |
| Backend | FastAPI (Python) | Performant, async, documentation auto |
| Base de données | PostgreSQL | Robuste, relationnelle, scalable |
| IA/ML | scikit-learn + pandas | Simple, efficace pour un MVP |
| Conteneurisation | Docker + Docker Compose | Isolation, reproductibilité |
| Tests | Jest (front) + pytest (back) | Standards de l'industrie |
| Documentation | Notion + Jupyter Notebook | Collaboration + exploration données |
| Prototypage UI | Figma | Design collaboratif |
| Exploration données | Jupyter Notebook / Colab | Analyse interactive |
| Visualisation | Tableau (optionnel) | Dashboards avancés |

## 📁 Structure du Projet

```
Projet-IA/
├── README.md
├── docker-compose.yml
├── .env.example
├── docs/
│   ├── ARCHITECTURE.md
│   ├── PLANNING.md
│   ├── JOURNAL_IA.md
│   ├── PRESENTATION.md
│   └── LIVRABLES.md
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── app/
│   │   ├── main.py
│   │   ├── models/
│   │   ├── routes/
│   │   ├── services/
│   │   └── database/
│   └── tests/
├── frontend/
│   ├── Dockerfile
│   ├── package.json
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   └── App.jsx
│   └── tests/
├── ia/
│   ├── notebooks/
│   │   └── exploration.ipynb
│   ├── scripts/
│   │   ├── scraper.py
│   │   ├── train_model.py
│   │   └── predict.py
│   ├── models/
│   └── data/
└── database/
    └── init.sql
```

## 🚀 Démarrage Rapide

```bash
# Cloner le projet
git clone https://github.com/Menad-B/Projet-IA.git
cd Projet-IA

# Copier le fichier d'environnement
cp .env.example .env

# Lancer avec Docker Compose
docker-compose up --build

# Accéder à l'application
# Frontend : http://localhost:3000
# Backend API : http://localhost:8000
# Documentation API : http://localhost:8000/docs
```

## 📅 Planning (2 semaines)

Voir [docs/PLANNING.md](docs/PLANNING.md) pour le détail jour par jour.

## 👥 Auteur

- Menad B - Développeur Full Stack & IA

## 📄 Licence

MIT
