import React, { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { getStats, getPredictions } from '../services/api'

function Home() {
  const [stats, setStats] = useState(null)
  const [predictions, setPredictions] = useState([])

  useEffect(() => {
    getStats().then(setStats).catch(console.error)
    getPredictions().then(data => setPredictions(data.slice(0, 5))).catch(console.error)
  }, [])

  return (
    <div>
      {/* Hero Section */}
      <section className="text-center py-12">
        <h1 className="text-5xl font-bold mb-4">
          🏆 Pronostics IA
          <span className="block text-highlight mt-2">Coupe du Monde 2026</span>
        </h1>
        <p className="text-xl text-gray-300 max-w-2xl mx-auto">
          Prédictions des résultats des matchs par Intelligence Artificielle,
          basées sur les classements FIFA et l'historique des confrontations.
        </p>
      </section>

      {/* Stats Cards */}
      {stats && (
        <section className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-12">
          <div className="card text-center">
            <p className="text-4xl font-bold text-highlight">{stats.total_teams}</p>
            <p className="text-gray-300 mt-2">Équipes analysées</p>
          </div>
          <div className="card text-center">
            <p className="text-4xl font-bold text-yellow-400">{stats.total_predictions}</p>
            <p className="text-gray-300 mt-2">Pronostics générés</p>
          </div>
          <div className="card text-center">
            <p className="text-4xl font-bold text-green-400">{(stats.model_accuracy * 100).toFixed(0)}%</p>
            <p className="text-gray-300 mt-2">Précision du modèle</p>
          </div>
        </section>
      )}

      {/* Recent Predictions */}
      <section>
        <div className="flex justify-between items-center mb-6">
          <h2 className="text-2xl font-bold">Derniers Pronostics</h2>
          <Link to="/predictions" className="btn-primary">Voir tout →</Link>
        </div>
        <div className="space-y-4">
          {predictions.map((p, i) => (
            <div key={i} className="card flex items-center justify-between">
              <div className="flex items-center gap-4">
                <span className="text-lg font-semibold">{p.home_team?.name}</span>
                <span className="text-gray-400">vs</span>
                <span className="text-lg font-semibold">{p.away_team?.name}</span>
              </div>
              <div className="text-right">
                <p className="text-highlight font-bold">{p.predicted_winner}</p>
                <p className="text-sm text-gray-400">Confiance: {(p.confidence * 100).toFixed(0)}%</p>
              </div>
            </div>
          ))}
          {predictions.length === 0 && (
            <p className="text-gray-400 text-center py-8">
              Aucune prédiction disponible. Lancez le modèle IA pour générer des pronostics.
            </p>
          )}
        </div>
      </section>
    </div>
  )
}

export default Home
