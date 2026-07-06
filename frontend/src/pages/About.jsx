import React from 'react'

function About() {
  return (
    <div className="max-w-3xl mx-auto">
      <h1 className="text-3xl font-bold mb-8">ℹ️ À propos du projet</h1>

      <div className="card mb-6">
        <h2 className="text-xl font-bold mb-3 text-highlight">🎯 Objectif</h2>
        <p className="text-gray-300">
          Ce projet utilise l'Intelligence Artificielle pour prédire les résultats
          des matchs de la Coupe du Monde 2026. Il combine scraping de données,
          Machine Learning et une interface web moderne.
        </p>
      </div>

      <div className="card mb-6">
        <h2 className="text-xl font-bold mb-3 text-highlight">🧠 Méthodologie IA</h2>
        <ul className="space-y-2 text-gray-300">
          <li>📊 <strong>Données</strong> : Classements FIFA, historique des confrontations</li>
          <li>🔧 <strong>Algorithme</strong> : Random Forest Classifier (scikit-learn)</li>
          <li>📈 <strong>Features</strong> : Classement, taux de victoire, différence de buts</li>
          <li>✅ <strong>Évaluation</strong> : Cross-validation 5-fold, accuracy ~65%</li>
        </ul>
      </div>

      <div className="card mb-6">
        <h2 className="text-xl font-bold mb-3 text-highlight">🛠️ Stack Technique</h2>
        <div className="grid grid-cols-2 gap-4 text-gray-300">
          <div>
            <h3 className="font-bold text-white">Frontend</h3>
            <p>React + Vite + TailwindCSS</p>
          </div>
          <div>
            <h3 className="font-bold text-white">Backend</h3>
            <p>FastAPI (Python)</p>
          </div>
          <div>
            <h3 className="font-bold text-white">IA/ML</h3>
            <p>scikit-learn + pandas</p>
          </div>
          <div>
            <h3 className="font-bold text-white">Infrastructure</h3>
            <p>Docker + PostgreSQL</p>
          </div>
        </div>
      </div>

      <div className="card">
        <h2 className="text-xl font-bold mb-3 text-highlight">⚠️ Avertissement</h2>
        <p className="text-gray-300">
          Les prédictions sont fournies à titre éducatif uniquement. Le football
          reste imprévisible et aucun modèle ne peut garantir des résultats exacts.
          Ce projet est une démonstration technique de Machine Learning appliqué au sport.
        </p>
      </div>
    </div>
  )
}

export default About
