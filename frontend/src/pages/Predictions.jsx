import React, { useState, useEffect } from 'react'
import { getPredictions } from '../services/api'

function Predictions() {
  const [predictions, setPredictions] = useState([])

  useEffect(() => {
    getPredictions().then(setPredictions).catch(console.error)
  }, [])

  const getProbBar = (prob) => {
    return (
      <div className="w-full bg-white/10 rounded-full h-2">
        <div
          className="bg-highlight h-2 rounded-full transition-all"
          style={{ width: `${prob * 100}%` }}
        />
      </div>
    )
  }

  return (
    <div>
      <h1 className="text-3xl font-bold mb-8">🔮 Pronostics IA</h1>

      <div className="space-y-4">
        {predictions.map((p, i) => (
          <div key={i} className="card">
            <div className="flex items-center justify-between mb-4">
              <h3 className="text-lg font-bold">
                {p.home_team?.name} vs {p.away_team?.name}
              </h3>
              <span className="px-3 py-1 bg-highlight/20 rounded-full text-sm">
                {p.stage || 'Phase de groupes'}
              </span>
            </div>

            <div className="grid grid-cols-3 gap-4 mb-4">
              <div className="text-center">
                <p className="text-sm text-gray-400 mb-1">Victoire {p.home_team?.name}</p>
                <p className="text-xl font-bold text-green-400">{(p.home_win_prob * 100).toFixed(0)}%</p>
                {getProbBar(p.home_win_prob)}
              </div>
              <div className="text-center">
                <p className="text-sm text-gray-400 mb-1">Match Nul</p>
                <p className="text-xl font-bold text-yellow-400">{(p.draw_prob * 100).toFixed(0)}%</p>
                {getProbBar(p.draw_prob)}
              </div>
              <div className="text-center">
                <p className="text-sm text-gray-400 mb-1">Victoire {p.away_team?.name}</p>
                <p className="text-xl font-bold text-blue-400">{(p.away_win_prob * 100).toFixed(0)}%</p>
                {getProbBar(p.away_win_prob)}
              </div>
            </div>

            <div className="border-t border-white/10 pt-3 flex justify-between">
              <span className="text-sm">
                Prédiction : <span className="font-bold text-highlight">{p.predicted_winner}</span>
              </span>
              <span className="text-sm text-gray-400">
                Confiance : {(p.confidence * 100).toFixed(0)}%
              </span>
            </div>
          </div>
        ))}
      </div>

      {predictions.length === 0 && (
        <div className="card text-center py-12">
          <p className="text-4xl mb-4">🤖</p>
          <p className="text-gray-400">
            Aucune prédiction disponible.<br/>
            Lancez le pipeline IA pour générer des pronostics.
          </p>
        </div>
      )}
    </div>
  )
}

export default Predictions
