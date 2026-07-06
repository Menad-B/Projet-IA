# 📅 Planning Simplifié - 2 Semaines

## 🎯 Principe

> **Mon rôle** : donner des instructions aux outils IA, valider, documenter.
> **Rôle de l'IA** : coder, designer, tester, debug.
> **Temps estimé par jour** : 1h à 2h max d'implication humaine.

---

## 📅 SEMAINE 1 : Backend & IA (piloté par l'IA)

### Jour 1 - Lancement du projet
**Mon action** : Donner les consignes à Claude Code / GitHub Copilot

| Ce que je fais | Ce que l'IA fait |
|----------------|------------------|
| Décrire l'architecture voulue | Générer docker-compose.yml, Dockerfiles |
| Valider la structure | Créer le schéma de BDD |
| Documenter dans le journal | Écrire le code de base FastAPI |

---

### Jour 2 - Données
**Mon action** : Demander à l'IA de scraper des données FIFA

| Ce que je fais | Ce que l'IA fait |
|----------------|------------------|
| Indiquer les sources de données | Écrire le scraper Python |
| Vérifier que les données sont cohérentes | Parser, nettoyer, sauvegarder |

---

### Jour 3 - Exploration des données
**Mon action** : Demander un notebook d'exploration

| Ce que je fais | Ce que l'IA fait |
|----------------|------------------|
| Lire les graphiques | Créer le notebook Jupyter |
| Comprendre les patterns | Faire les analyses statistiques |

---

### Jour 4 - Entraînement du modèle
**Mon action** : Lancer le script et lire les métriques

| Ce que je fais | Ce que l'IA fait |
|----------------|------------------|
| `python train_model.py` | Coder le pipeline ML complet |
| Lire accuracy / F1-score | Choisir l'algo, tuner, évaluer |

---

### Jour 5 - API
**Mon action** : Tester les endpoints via Swagger

| Ce que je fais | Ce que l'IA fait |
|----------------|------------------|
| Ouvrir http://localhost:8000/docs | Créer les routes API |
| Vérifier les réponses JSON | Intégrer le modèle dans l'API |

---

### Jour 6-7 - Stabilisation + Bilan S1
**Mon action** : Valider que tout marche, remplir le journal

| Ce que je fais | Ce que l'IA fait |
|----------------|------------------|
| `docker-compose up` → ça marche ? | Corriger les bugs |
| Remplir JOURNAL_IA.md | Écrire les tests |
| Bilan de la semaine | - |

---

## 📅 SEMAINE 2 : Frontend & Livraison

### Jour 8-9 - Interface web
**Mon action** : Décrire l'interface voulue à v0 / Claude Artifacts

| Ce que je fais | Ce que l'IA fait |
|----------------|------------------|
| "Je veux une page avec les pronostics" | Générer les composants React |
| Valider le rendu visuel | Coder pages, routing, style |

---

### Jour 10 - Connexion front/back
**Mon action** : Vérifier que les données s'affichent

| Ce que je fais | Ce que l'IA fait |
|----------------|------------------|
| Ouvrir http://localhost:3000 | Connecter l'API au frontend |
| Signaler les bugs visuels | Corriger |

---

### Jour 11 - Dockerisation finale
**Mon action** : `docker-compose up --build` et vérifier

| Ce que je fais | Ce que l'IA fait |
|----------------|------------------|
| Lancer Docker | Optimiser les Dockerfiles |
| Vérifier les 3 services | Résoudre les problèmes réseau |

---

### Jour 12 - Revue par IA
**Mon action** : Soumettre le code à CodeRabbit

| Ce que je fais | Ce que l'IA fait |
|----------------|------------------|
| Créer la Pull Request | CodeRabbit review le code |
| Lire les suggestions | Appliquer les corrections |

---

### Jour 13 - Documentation & Présentation
**Mon action** : Relire et personnaliser

| Ce que je fais | Ce que l'IA fait |
|----------------|------------------|
| Ajouter mon ressenti personnel | Générer les slides |
| Compléter le journal IA | Rédiger la documentation finale |

---

### Jour 14 - Livraison
**Mon action** : Présentation finale

| Ce que je fais | Ce que l'IA fait |
|----------------|------------------|
| Présenter le projet | - |
| Montrer la démo | - |
| Expliquer le processus IA | - |

---

## 📊 Résumé : Répartition Humain vs IA

| Métrique | Humain | IA |
|----------|--------|-----|
| Lignes de code écrites | ~0 | ~100% |
| Temps passé par jour | 1-2h | Illimité |
| Décisions d'architecture | ✅ | Suggestions |
| Debug | Signaler le problème | Résoudre |
| Documentation | Relire + personnaliser | Rédiger |
| Présentation finale | ✅ | Support (slides) |
