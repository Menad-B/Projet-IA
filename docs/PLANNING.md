# 📅 Planning Détaillé - 2 Semaines

## Vue d'ensemble

| Semaine | Focus | Objectif |
|---------|-------|----------|
| Semaine 1 | Infrastructure + Data + IA | Backend fonctionnel avec modèle entraîné |
| Semaine 2 | Frontend + Intégration + Polish | Application complète déployable |

---

## 📅 SEMAINE 1 : Backend, Data & IA

### Jour 1 (Lundi) - Setup & Architecture
**Objectif** : Environnement de développement opérationnel

| Tâche | Durée | Livrable |
|-------|--------|----------|
| Initialiser le repo Git + structure | 1h | Repo structuré |
| Configurer Docker Compose (PostgreSQL + FastAPI) | 2h | docker-compose.yml fonctionnel |
| Créer le schéma de base de données | 1h | init.sql |
| Configurer FastAPI avec connexion BDD | 2h | API /health fonctionnel |
| Documenter l'architecture (ARCHITECTURE.md) | 1h | Documentation |

**Livrable** : `docker-compose up` démarre le backend + BDD ✅

---

### Jour 2 (Mardi) - Scraping des Données
**Objectif** : Collecter les statistiques des équipes

| Tâche | Durée | Livrable |
|-------|--------|----------|
| Identifier les sources de données (FIFA rankings, historique matchs) | 1h | Liste des sources |
| Développer le scraper Python (BeautifulSoup/requests) | 3h | scraper.py |
| Parser et nettoyer les données | 2h | CSV/JSON propres |
| Insérer les données en BDD | 1h | Tables peuplées |

**Livrable** : Données de 32+ équipes en base ✅

---

### Jour 3 (Mercredi) - Exploration & Préparation des Données
**Objectif** : Comprendre et préparer les données pour le ML

| Tâche | Durée | Livrable |
|-------|--------|----------|
| Notebook d'exploration (Jupyter/Colab) | 2h | exploration.ipynb |
| Analyse statistique descriptive | 1h | Graphiques + insights |
| Feature engineering | 2h | Dataset prêt pour le ML |
| Créer le pipeline de préparation | 1h | prepare_data.py |

**Livrable** : Dataset nettoyé + notebook d'exploration ✅

---

### Jour 4 (Jeudi) - Entraînement du Modèle IA
**Objectif** : Modèle ML fonctionnel avec prédictions

| Tâche | Durée | Livrable |
|-------|--------|----------|
| Choisir et implémenter le modèle (Random Forest) | 2h | train_model.py |
| Entraîner et évaluer (cross-validation) | 2h | Métriques de performance |
| Sauvegarder le modèle (joblib/pickle) | 30min | model.pkl |
| Créer le script de prédiction | 1.5h | predict.py |

**Livrable** : Modèle entraîné avec accuracy > 60% ✅

---

### Jour 5 (Vendredi) - API de Prédiction
**Objectif** : Endpoint API pour obtenir les pronostics

| Tâche | Durée | Livrable |
|-------|--------|----------|
| Créer les routes API (GET /predictions, GET /teams) | 2h | Routes fonctionnelles |
| Intégrer le modèle dans l'API | 2h | Prédictions en temps réel |
| Écrire les tests pytest | 1.5h | Tests passants |
| Documenter l'API (Swagger auto) | 30min | /docs accessible |

**Livrable** : API complète avec documentation Swagger ✅

---

### Jour 6 (Samedi) - Tests & Stabilisation Backend
**Objectif** : Backend robuste et testé

| Tâche | Durée | Livrable |
|-------|--------|----------|
| Tests unitaires complémentaires | 2h | Couverture > 70% |
| Tests d'intégration API | 1.5h | Scénarios E2E |
| Gestion des erreurs et logging | 1.5h | Logs structurés |
| Documentation API complète | 1h | README backend |

**Livrable** : Backend stable et testé ✅

---

### Jour 7 (Dimanche) - Revue & Préparation Semaine 2
**Objectif** : Bilan + préparation frontend

| Tâche | Durée | Livrable |
|-------|--------|----------|
| Revue du code backend | 1h | Code review |
| Maquettes UI (Figma) | 2h | Wireframes |
| Préparer le setup React | 1h | Projet React initialisé |
| Journal IA - bilan semaine 1 | 1h | JOURNAL_IA.md mis à jour |

**Livrable** : Maquettes validées + bilan S1 ✅

---

## 📅 SEMAINE 2 : Frontend, Intégration & Présentation

### Jour 8 (Lundi) - Setup Frontend React
**Objectif** : Application React fonctionnelle connectée à l'API

| Tâche | Durée | Livrable |
|-------|--------|----------|
| Initialiser React + Vite + TailwindCSS | 1.5h | Projet configuré |
| Créer les composants de base (Header, Footer, Layout) | 2h | Structure UI |
| Configurer le routing (React Router) | 1h | Navigation |
| Connecter à l'API backend (axios/fetch) | 1.5h | Données affichées |

**Livrable** : Frontend qui affiche les données de l'API ✅

---

### Jour 9 (Mardi) - Pages Principales
**Objectif** : Pages de pronostics et détails des équipes

| Tâche | Durée | Livrable |
|-------|--------|----------|
| Page d'accueil (dashboard pronostics) | 2.5h | Page accueil |
| Page détail équipe | 2h | Statistiques équipe |
| Page pronostics matchs | 2h | Prédictions affichées |
| Composants de visualisation (graphiques) | 1.5h | Charts intégrés |

**Livrable** : 3 pages fonctionnelles avec graphiques ✅

---

### Jour 10 (Mercredi) - UI/UX & Responsive
**Objectif** : Interface professionnelle et responsive

| Tâche | Durée | Livrable |
|-------|--------|----------|
| Design system (couleurs, typographie, spacing) | 1h | Tokens design |
| Responsive mobile/tablette | 2h | UI adaptative |
| Animations et transitions | 1h | UX fluide |
| Dark mode (optionnel) | 1h | Thème sombre |
| Tests Jest composants | 2h | Tests UI |

**Livrable** : Interface responsive et testée ✅

---

### Jour 11 (Jeudi) - Dockerisation Complète
**Objectif** : Tout fonctionne dans Docker

| Tâche | Durée | Livrable |
|-------|--------|----------|
| Dockerfile frontend (multi-stage build) | 1.5h | Image optimisée |
| Dockerfile backend optimisé | 1h | Image légère |
| Docker Compose complet (3 services) | 1.5h | Orchestration |
| Variables d'environnement (.env) | 30min | Configuration |
| Tests en environnement Docker | 1.5h | Validation |

**Livrable** : `docker-compose up` lance tout le projet ✅

---

### Jour 12 (Vendredi) - Tests E2E & Qualité
**Objectif** : Application fiable et testée de bout en bout

| Tâche | Durée | Livrable |
|-------|--------|----------|
| Tests Cypress E2E | 2.5h | Scénarios utilisateur |
| Performance et optimisation | 1.5h | Lighthouse > 80 |
| Sécurité basique (CORS, validation) | 1h | Headers sécurisés |
| Documentation utilisateur | 1h | Guide d'utilisation |

**Livrable** : Application stable et performante ✅

---

### Jour 13 (Samedi) - Présentation & Documentation
**Objectif** : Tout documenter pour la présentation

| Tâche | Durée | Livrable |
|-------|--------|----------|
| Finaliser le journal IA (JOURNAL_IA.md) | 1.5h | Bilan complet |
| Préparer la présentation (slides) | 2.5h | Support de présentation |
| Enregistrer une démo vidéo (optionnel) | 1h | Vidéo démo |
| README final avec badges et screenshots | 1h | README professionnel |

**Livrable** : Documentation complète + présentation ✅

---

### Jour 14 (Dimanche) - Polish & Livraison
**Objectif** : Version finale prête à livrer

| Tâche | Durée | Livrable |
|-------|--------|----------|
| Derniers correctifs et polish | 2h | Version stable |
| Tag de release Git (v1.0.0) | 30min | Release |
| Vérification finale Docker | 1h | Déploiement OK |
| Présentation de répétition | 1.5h | Présentation rodée |

**Livrable** : 🎉 MVP v1.0.0 livré et présentable ✅

---

## 📊 Résumé des Livrables par Semaine

### Semaine 1
- [x] Architecture Docker fonctionnelle
- [x] Base de données avec données réelles
- [x] Modèle IA entraîné
- [x] API REST complète
- [x] Tests backend

### Semaine 2
- [x] Interface React responsive
- [x] Intégration complète front/back
- [x] Dockerisation totale
- [x] Tests E2E
- [x] Documentation & Présentation
