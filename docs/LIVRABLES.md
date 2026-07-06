# 📦 Livrables du Projet

## Liste Complète des Livrables

### 🔧 Livrables Techniques

| # | Livrable | Format | Localisation |
|---|----------|--------|--------------|
| 1 | Code source complet | Git repo | `/` |
| 2 | Docker Compose fonctionnel | YAML | `docker-compose.yml` |
| 3 | API REST documentée | Swagger | `http://localhost:8000/docs` |
| 4 | Modèle IA entraîné | .pkl | `ia/models/` |
| 5 | Interface web responsive | React app | `http://localhost:3000` |
| 6 | Base de données initialisée | SQL | `database/init.sql` |
| 7 | Tests automatisés | pytest + Jest | `backend/tests/` + `frontend/tests/` |

### 📄 Livrables Documentaires

| # | Livrable | Format | Localisation |
|---|----------|--------|--------------|
| 8 | README complet | Markdown | `README.md` |
| 9 | Architecture technique | Markdown + diagrammes | `docs/ARCHITECTURE.md` |
| 10 | Planning détaillé | Markdown | `docs/PLANNING.md` |
| 11 | Journal IA quotidien | Markdown (tableau) | `docs/JOURNAL_IA.md` |
| 12 | Plan de présentation | Markdown | `docs/PRESENTATION.md` |
| 13 | Notebook d'exploration | Jupyter (.ipynb) | `ia/notebooks/` |

### 🎤 Livrables de Présentation

| # | Livrable | Format | Localisation |
|---|----------|--------|--------------|
| 14 | Slides de présentation | PDF/PPTX | `docs/slides/` |
| 15 | Démo live | Docker | En séance |
| 16 | Vidéo démo (optionnel) | MP4 | `docs/demo/` |

---

## ✅ Critères de Validation

### MVP Minimum Viable Product

- [ ] `docker-compose up` démarre les 3 services sans erreur
- [ ] L'API retourne des prédictions au format JSON
- [ ] Le frontend affiche les pronostics
- [ ] Le modèle a une accuracy > 55%
- [ ] La documentation est complète
- [ ] Le journal IA est rempli (14 jours)

### Critères Bonus

- [ ] Dark mode
- [ ] Graphiques interactifs
- [ ] Tests E2E Cypress
- [ ] CI/CD GitHub Actions
- [ ] Performance Lighthouse > 80
- [ ] Déploiement cloud

---

## 📅 Échéances

| Échéance | Livrable |
|----------|----------|
| Fin Jour 1 | Architecture + Docker base |
| Fin Jour 4 | Modèle IA entraîné |
| Fin Jour 5 | API complète |
| Fin Jour 7 | Backend terminé |
| Fin Jour 10 | Frontend terminé |
| Fin Jour 11 | Dockerisation complète |
| Fin Jour 13 | Documentation + Présentation |
| Fin Jour 14 | 🎉 MVP v1.0.0 |
