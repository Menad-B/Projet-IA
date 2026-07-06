import React, { useState, useEffect } from 'react'
import { getTeams } from '../services/api'

function Teams() {
  const [teams, setTeams] = useState([])

  useEffect(() => {
    getTeams().then(setTeams).catch(console.error)
  }, [])

  return (
    <div>
      <h1 className="text-3xl font-bold mb-8">🏳️ Équipes Qualifiées</h1>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {teams.map((team) => (
          <div key={team.id} className="card hover:border-highlight/50 transition-all cursor-pointer">
            <div className="flex items-center justify-between">
              <div>
                <h3 className="text-lg font-bold">{team.name}</h3>
                <p className="text-sm text-gray-400">{team.confederation}</p>
              </div>
              <div className="text-right">
                <p className="text-2xl font-bold text-highlight">#{team.fifa_ranking}</p>
                <p className="text-xs text-gray-400">FIFA Ranking</p>
              </div>
            </div>
            <div className="mt-3 flex gap-2">
              <span className="px-2 py-1 bg-white/10 rounded text-xs">{team.country_code}</span>
              {team.group_stage && (
                <span className="px-2 py-1 bg-highlight/20 rounded text-xs">Groupe {team.group_stage}</span>
              )}
            </div>
          </div>
        ))}
      </div>

      {teams.length === 0 && (
        <p className="text-gray-400 text-center py-12">Chargement des équipes...</p>
      )}
    </div>
  )
}

export default Teams
