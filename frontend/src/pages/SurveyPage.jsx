import { useEffect, useState } from 'react'
import { useLocation, useNavigate } from 'react-router-dom'
import { fetchSurvey, submitSurveyAnswers } from '../services/api'

const sections = ['onboarding', 'personality', 'skills', 'interests', 'values', 'career_awareness']

function SurveyPage() {
  const location = useLocation()
  const navigate = useNavigate()
  const [sessionId] = useState(location.state?.sessionId)
  const [sectionIndex, setSectionIndex] = useState(0)
  const [questions, setQuestions] = useState([])
  const [answers, setAnswers] = useState({})

  useEffect(() => {
    const section = sections[sectionIndex]
    if (section === 'onboarding') {
      setQuestions([
        { id: 'age', text_en: 'Age', type: 'text' },
        { id: 'country', text_en: 'Country', type: 'text' },
        { id: 'education_level', text_en: 'Education Level', type: 'text' }
      ])
    } else {
      fetchSurvey(section).then(setQuestions)
    }
  }, [sectionIndex])

  const handleChange = (qid, value) => {
    setAnswers(prev => ({ ...prev, [qid]: value }))
  }

  const handleSubmit = async () => {
    const section = sections[sectionIndex]
    if (section === 'onboarding') {
      // skip sending
    } else {
      await submitSurveyAnswers(section, {
        session_id: sessionId,
        answers: Object.entries(answers).map(([question_id, value]) => ({ question_id, value }))
      })
    }
    if (sectionIndex < sections.length - 1) {
      setSectionIndex(sectionIndex + 1)
      setAnswers({})
    } else {
      navigate('/games', { state: { sessionId } })
    }
  }

  return (
    <div className="survey">
      <h2>Step {sectionIndex + 1} of {sections.length}: {sections[sectionIndex]}</h2>
      {questions.map(q => (
        <div key={q.id} className="question">
          <label>{q.text_en}</label>
          <input type="text" onChange={(e) => handleChange(q.id, e.target.value)} />
        </div>
      ))}
      <button onClick={handleSubmit}>Next</button>
    </div>
  )
}

export default SurveyPage
