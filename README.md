# 🏆 Pronostics IA - Coupe du Monde 2026

## 🎯 Objectif du Projet

> **Ce projet n'est PAS un projet de développement classique.**
> L'objectif est de **faire réaliser un projet complet par des outils IA**, en minimisant l'implication technique humaine.
> Le développeur humain joue le rôle de **chef d'orchestre** : il donne les instructions, valide les résultats, et documente l'expérience.

## Philosophie

| Rôle | Qui ? |
|------|-------|
| Conception & directives | 👤 Humain |
| Codage, debug, tests | 🤖 IA (Copilot, Claude, Cursor, v0...) |
| Validation & documentation | 👤 Humain |
| Design UI | 🤖 IA (v0, Figma Make, Claude Artifacts) |
| Revue de code | 🤖 IA (CodeRabbit) |
| Rédaction docs | 🤖 IA (ChatGPT, Claude) |

## 🏗️ Architecture (simplifiée)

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

## 🛠️ Outils IA utilisés (Slide 07)

| Catégorie | Outil | Rôle |
|-----------|-------|------|
| **A - Code** | GitHub Copilot, Claude Code, Cursor | Génèrent tout le code |
| **B - Design** | v0, Figma Make, Claude Artifacts | Génèrent l'interface |
| **C - Revue** | CodeRabbit, MCP servers | Vérifient la qualité |
| **D - Docs** | ChatGPT/Claude, Confluence, NotebookLM | Rédigent la documentation |

## 🚀 Démarrage Rapide

```bash
git clone https://github.com/Menad-B/Projet-IA.git
cd Projet-IA
cp .env.example .env
docker-compose up --build

# Frontend : http://localhost:3000
# Backend API : http://localhost:8000/docs
```

## 📅 Planning

Voir [docs/PLANNING.md](docs/PLANNING.md) - planning simplifié sur 2 semaines.

## 📓 Journal IA

Voir [docs/JOURNAL_IA.md](docs/JOURNAL_IA.md) - notes quotidiennes sur ce que l'IA a fait vs ce que j'ai fait.

## 👥 Auteur

- Menad B - Chef de projet & orchestrateur IA

## 📄 Licence

MIT
