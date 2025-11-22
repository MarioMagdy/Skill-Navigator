import { useNavigate } from 'react-router-dom'
import { createSession } from '../services/api'
import './HomePage.css'

function HomePage() {
  const navigate = useNavigate()

  const startJourney = async () =>
    {
      const data = await createSession({})
      navigate('/start', { state: { sessionId: data.session_id } })
    }

  return (
    <div className="hero">
      <h1>Discover your future career in 20 minutes</h1>
      <p>Answer a guided survey, play quick games, and get AI-backed recommendations tailored for the MENA region.</p>
      <button onClick={startJourney}>Start my career journey</button>
    </div>
  )
}

export default HomePage
