import { useEffect, useState } from 'react'
import { useParams, useLocation } from 'react-router-dom'
import { fetchResults } from '../services/api'

function ResultsPage() {
  const { sessionId } = useParams()
  const location = useLocation()
  const [results, setResults] = useState(location.state?.results)

  useEffect(() => {
    if (!results) {
      fetchResults(sessionId).then(setResults)
    }
  }, [sessionId])

  if (!results) return <p>Loading results...</p>

  return (
    <div className="results">
      <h2>Top Career Matches</h2>
      {results.top_careers?.map(c => (
        <div key={c.career_id} className="card">
          <h3>{c.career_name}</h3>
          <p>Fit score: {c.fit_score}</p>
          <p>{c.reasoning}</p>
        </div>
      ))}
    </div>
  )
}

export default ResultsPage
