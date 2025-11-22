import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:5000'
})

export const createSession = (payload) => api.post('/session', payload).then(res => res.data)
export const fetchSurvey = (section) => api.get(`/survey/${section}`).then(res => res.data)
export const submitSurveyAnswers = (section, payload) => api.post(`/survey/${section}/answers`, payload)
export const fetchGames = () => api.get('/games/definitions').then(res => res.data)
export const submitGameResult = (gameId, payload) => api.post(`/games/${gameId}/results`, payload)
export const runAnalysis = (sessionId) => api.post('/analysis/run', { session_id: sessionId }).then(res => res.data)
export const fetchResults = (sessionId) => api.get(`/analysis/results/${sessionId}`).then(res => res.data)

export const listCareers = (token) => api.get('/admin/careers', { headers: { 'X-Admin-Token': token } }).then(res => res.data)
export const updateCareer = (id, data, token) => api.put(`/admin/careers/${id}`, data, { headers: { 'X-Admin-Token': token } }).then(res => res.data)

export default api
