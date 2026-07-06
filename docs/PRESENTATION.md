# 🎤 Plan de Présentation Finale

## Informations

- **Durée** : 15-20 minutes + 5 min questions
- **Public** : Technique et non-technique
- **Format** : Slides + Démo live

---

## 📋 Structure de la Présentation

### Slide 1 - Page de Titre (30 sec)
> **Pronostics IA - Coupe du Monde 2026**
> Prédiction de résultats sportifs par Machine Learning
> [Votre nom] - [Date]

---

### Slide 2 - Problématique (1 min)
- Peut-on prédire les résultats de football avec l'IA ?
- Quelles données utiliser ?
- Quelle fiabilité attendre ?

---

### Slide 3 - Objectifs du Projet (1 min)
1. Collecter des données statistiques réelles
2. Entraîner un modèle de Machine Learning
3. Afficher les prédictions dans une interface web
4. Dockeriser l'ensemble pour le déploiement

---

### Slide 4 - Architecture Technique (2 min)
- Schéma d'architecture (diagramme)
- Technologies choisies et justification
- Flux de données

---

### Slide 5 - Collecte de Données (2 min)
- Sources utilisées (FIFA, historique matchs)
- Processus de scraping
- Volume de données : X équipes, Y matchs
- Nettoyage et préparation

---

### Slide 6 - Le Modèle IA (3 min)
- Algorithme : Random Forest Classifier
- Features utilisées :
  - Classement FIFA
  - Historique des confrontations directes
  - Forme récente (5 derniers matchs)
  - Buts marqués/encaissés
- Résultats :
  - Accuracy : XX%
  - F1-Score : XX%
  - Matrice de confusion

---

### Slide 7 - Démonstration Live (5 min)
1. Lancer `docker-compose up`
2. Montrer l'interface web
3. Naviguer dans les pronostics
4. Montrer un pronostic détaillé
5. Montrer la documentation API (Swagger)

---

### Slide 8 - Résultats & Analyse (2 min)
- Précision des prédictions
- Comparaison avec les bookmakers
- Limites identifiées
- Cas où le modèle se trompe et pourquoi

---

### Slide 9 - Retour d'Expérience IA (2 min)
- Tableau avantages/inconvénients (résumé du journal)
- Ce que l'IA fait bien vs ce qu'elle fait mal
- Impact sur la productivité
- Éthique et biais

---

### Slide 10 - Améliorations Futures (1 min)
- Ajouter plus de features (météo, blessures, etc.)
- Deep Learning (LSTM pour séries temporelles)
- Prédictions en temps réel
- Déploiement cloud (AWS/GCP)
- Application mobile

---

### Slide 11 - Conclusion (1 min)
- Résumé des réalisations
- Leçons apprises
- L'IA comme outil d'aide à la décision, pas de vérité absolue

---

### Slide 12 - Questions & Réponses

---

## 🎯 Points Clés à Retenir (pour le jury)

1. **Technique** : Pipeline ML complet (data → model → API → UI)
2. **DevOps** : Dockerisation complète, reproductible
3. **Méthodologie** : Planning structuré, documentation continue
4. **Esprit critique** : Journal des avantages/inconvénients de l'IA
5. **Livrable** : MVP fonctionnel démontrable

---

## 💡 Conseils pour la Présentation

- [ ] Tester la démo AVANT la présentation
- [ ] Avoir un plan B si Docker ne fonctionne pas (screenshots/vidéo)
- [ ] Préparer les réponses aux questions courantes :
  - "Pourquoi Random Forest et pas Deep Learning ?"
  - "Quelle est la fiabilité réelle ?"
  - "Comment gérer les mises à jour de données ?"
  - "Et si une équipe clé est blessée ?"
- [ ] Chronométrer la présentation (max 20 min)
- [ ] Préparer une version PDF des slides en backup
