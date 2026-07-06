# 🏗️ Architecture Technique

## Vue d'ensemble

```mermaid
graph TB
    subgraph Docker["Docker Compose"]
        subgraph FE["Frontend - React"]
            UI[Interface Web]
            Charts[Graphiques]
            Router[React Router]
        end
        
        subgraph BE["Backend - FastAPI"]
            API[REST API]
            ML[Module ML]
            Scraper[Scraper]
        end
        
        subgraph DB["Database"]
            PG[(PostgreSQL)]
        end
    end
    
    UI --> API
    API --> PG
    API --> ML
    Scraper --> PG
    ML --> PG
    
    Internet[Sources Web] --> Scraper
```

## Outils IA utilisés (Slide 07 - La Boîte à Outils)

### A - Code et agents
| Outil | Usage dans le projet |
|-------|---------------------|
| **GitHub Copilot** | Complétion en ligne + chat - développement backend/frontend |
| **Claude Code** | Codage agentique - pipeline IA, scripts, Docker |
| **Cursor** | IDE nativement IA - développement quotidien |

### B - Design → code
| Outil | Usage dans le projet |
|-------|---------------------|
| **v0** | Génération de composants React (cartes, layouts, pages) |
| **Figma Make** | Maquettes UI transformées en code frontend |
| **Claude Artifacts** | Prototypage rapide d'UI et de snippets de code |

### C - Revue et qualité
| Outil | Usage dans le projet |
|-------|---------------------|
| **CodeRabbit** | Revue automatique des Pull Requests par IA |
| **MCP servers** | Connecteurs GitHub pour automatisation CI/CD |

### D - Planifier et documenter
| Outil | Usage dans le projet |
|-------|---------------------|
| **ChatGPT / Claude** | Cadrage, découpage du planning, débogage |
| **Confluence** | Notes structurées, documentation du parcours |
| **YouTube & NotebookLM** | Tutoriels vidéo + prise de notes augmentée par IA |

---

### 1. Frontend (React + Vite)

**Responsabilités :**
- Afficher les pronostics des matchs
- Visualiser les statistiques des équipes
- Interface responsive et moderne

**Stack :**
- React 18 + Vite
- TailwindCSS (styling)
- Chart.js / Recharts (graphiques)
- Axios (appels API)
- React Router (navigation)

**Pages :**
| Page | Route | Description |
|------|-------|-------------|
| Accueil | `/` | Dashboard avec prochains matchs et pronostics |
| Équipes | `/teams` | Liste des 32 équipes qualifiées |
| Détail Équipe | `/teams/:id` | Stats détaillées d'une équipe |
| Pronostics | `/predictions` | Tous les pronostics IA |
| À propos | `/about` | Méthodologie IA |

---

### 2. Backend (FastAPI - Python)

**Responsabilités :**
- Servir les données via API REST
- Exécuter les prédictions ML
- Gérer le scraping de données

**Stack :**
- FastAPI (framework web)
- SQLAlchemy (ORM)
- Pydantic (validation)
- uvicorn (serveur ASGI)

**Endpoints :**
| Méthode | Route | Description |
|---------|-------|-------------|
| GET | `/api/health` | Status de l'API |
| GET | `/api/teams` | Liste des équipes |
| GET | `/api/teams/{id}` | Détail d'une équipe |
| GET | `/api/predictions` | Tous les pronostics |
| POST | `/api/predictions/match` | Prédiction pour un match spécifique |
| GET | `/api/stats` | Statistiques globales |
| POST | `/api/scraper/run` | Lancer le scraping |

---

### 3. Module IA (scikit-learn)

**Responsabilités :**
- Collecter les données (scraping)
- Préparer les features
- Entraîner le modèle
- Générer les prédictions

**Approche ML :**
- **Algorithme** : Random Forest Classifier
- **Features** : Classement FIFA, historique confrontations, forme récente, buts marqués/encaissés
- **Target** : Résultat du match (Victoire/Nul/Défaite)
- **Évaluation** : Accuracy, F1-score, matrice de confusion

**Pipeline :**
```
Scraping → Nettoyage → Feature Engineering → Entraînement → Évaluation → Sauvegarde
```

---

### 4. Base de Données (PostgreSQL)

**Schéma :**

```sql
-- Équipes
teams (id, name, country_code, fifa_ranking, confederation, group_stage)

-- Statistiques des équipes
team_stats (id, team_id, matches_played, wins, draws, losses, 
            goals_for, goals_against, form_last_5)

-- Matchs historiques
matches (id, home_team_id, away_team_id, home_score, away_score, 
         date, competition, stage)

-- Prédictions IA
predictions (id, home_team_id, away_team_id, predicted_winner,
             home_win_prob, draw_prob, away_win_prob, confidence,
             created_at)
```

---

### 5. Docker

**Services :**

| Service | Image | Port | Dépendances |
|---------|-------|------|-------------|
| frontend | node:20-alpine | 3000 | backend |
| backend | python:3.11-slim | 8000 | database |
| database | postgres:16-alpine | 5432 | - |

**Réseau :** Réseau bridge interne Docker

**Volumes :**
- `postgres_data` : Persistance des données PostgreSQL
- `model_data` : Stockage du modèle ML entraîné

---

## Flux de Données

```mermaid
sequenceDiagram
    participant U as Utilisateur
    participant F as Frontend
    participant B as Backend
    participant ML as Module IA
    participant DB as PostgreSQL
    participant W as Web (FIFA, etc.)

    Note over W,DB: Phase 1 - Collecte
    B->>W: Scraping statistiques
    W-->>B: Données brutes
    B->>DB: Stockage données nettoyées

    Note over ML,DB: Phase 2 - Entraînement
    ML->>DB: Récupération données
    ML->>ML: Entraînement modèle
    ML->>DB: Sauvegarde prédictions

    Note over U,DB: Phase 3 - Consultation
    U->>F: Visite le site
    F->>B: GET /api/predictions
    B->>DB: Query prédictions
    DB-->>B: Résultats
    B-->>F: JSON prédictions
    F-->>U: Affichage pronostics
```

---

## Sécurité

- CORS configuré (origines autorisées)
- Variables d'environnement pour les secrets
- Validation des entrées (Pydantic)
- Rate limiting sur les endpoints sensibles
- Pas de credentials en dur dans le code
