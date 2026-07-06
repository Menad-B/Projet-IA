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

## 🛠️ Technologies & Outils

### Stack Technique
| Composant | Technologie | Justification |
|-----------|-------------|---------------|
| Frontend | React + Vite + TailwindCSS | Rapide, moderne, écosystème riche |
| Backend | FastAPI (Python) | Performant, async, documentation auto |
| Base de données | PostgreSQL | Robuste, relationnelle, scalable |
| IA/ML | scikit-learn + pandas | Simple, efficace pour un MVP |
| Conteneurisation | Docker + Docker Compose | Isolation, reproductibilité |

### 🧰 Boîte à Outils (issue de la slide 07)

| Catégorie | Outil choisi | Usage dans le projet |
|-----------|--------------|----------------------|
| **A - Code et agents** | **GitHub Copilot** | Complétion en ligne + chat pour coder le backend/frontend |
| **A - Code et agents** | **Claude Code** | Codage agentique pour le pipeline IA et Docker |
| **A - Code et agents** | **Cursor** | IDE nativement IA pour le développement quotidien |
| **B - Design → code** | **v0** | Génération des composants React UI (pages, cartes) |
| **B - Design → code** | **Figma Make** | Maquettes UI → code frontend |
| **B - Design → code** | **Claude Artifacts** | Prototypage rapide d'UI et de snippets |
| **C - Revue et qualité** | **CodeRabbit** | Revue automatique des pull requests par IA |
| **C - Revue et qualité** | **MCP servers** | Connecteurs GitHub pour CI/CD et automatisation |
| **D - Planifier et documenter** | **ChatGPT / Claude** | Cadrage, découpage, débogage, rédaction |
| **D - Planifier et documenter** | **Confluence** | Notes, docs, parcours d'apprentissage |
| **D - Planifier et documenter** | **YouTube & NotebookLM** | Tutoriels vidéo + prise de notes IA |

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
