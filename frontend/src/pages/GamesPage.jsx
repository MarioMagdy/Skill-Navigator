import { useEffect, useState } from 'react'
import { useLocation, useNavigate } from 'react-router-dom'
import { fetchGames, submitGameResult, runAnalysis } from '../services/api'

function GamesPage() {
  const location = useLocation()
  const navigate = useNavigate()
  const [sessionId] = useState(location.state?.sessionId)
  const [games, setGames] = useState([])
  const [current, setCurrent] = useState(0)
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    fetchGames().then(setGames)
  }, [])

  const submit = async () => {
    const game = games[current]
    setLoading(true)
    await submitGameResult(game.id, { session_id: sessionId, performance_score: 80, enjoyment_score: 4, raw_data: {} })
    setLoading(false)
    if (current < games.length - 1) {
      setCurrent(current + 1)
    } else {
      const res = await runAnalysis(sessionId)
      navigate(`/results/${sessionId}`, { state: { results: res } })
    }
  }

  if (!games.length) return <p>Loading games...</p>
  const game = games[current]

  return (
    <div className="games">
      <h2>{game.title}</h2>
      <p>{game.description}</p>
      <button onClick={submit} disabled={loading}>{loading ? 'Submitting...' : 'Submit result'}</button>
    </div>
  )
}

export default GamesPage
