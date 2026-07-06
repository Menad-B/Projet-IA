import axios from 'axios'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: `${API_URL}/api`,
  timeout: 10000,
})

export async function getTeams() {
  const response = await api.get('/teams/')
  return response.data
}

export async function getTeam(id) {
  const response = await api.get(`/teams/${id}`)
  return response.data
}

export async function getPredictions() {
  const response = await api.get('/predictions/')
  return response.data
}

export async function predictMatch(homeTeamId, awayTeamId) {
  const response = await api.post('/predictions/match', {
    home_team_id: homeTeamId,
    away_team_id: awayTeamId,
  })
  return response.data
}

export async function getStats() {
  const response = await api.get('/stats/')
  return response.data
}

export default api
