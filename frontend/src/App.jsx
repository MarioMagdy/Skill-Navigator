import { Routes, Route } from 'react-router-dom'
import HomePage from './pages/HomePage'
import SurveyPage from './pages/SurveyPage'
import GamesPage from './pages/GamesPage'
import ResultsPage from './pages/ResultsPage'
import AdminPage from './pages/AdminPage'

function App() {
  return (
    <Routes>
      <Route path="/" element={<HomePage />} />
      <Route path="/start" element={<SurveyPage />} />
      <Route path="/games" element={<GamesPage />} />
      <Route path="/results/:sessionId" element={<ResultsPage />} />
      <Route path="/admin" element={<AdminPage />} />
    </Routes>
  )
}

export default App
