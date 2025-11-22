import { useEffect, useState } from 'react'
import { listCareers, updateCareer } from '../services/api'

function AdminPage() {
  const [token, setToken] = useState('')
  const [careers, setCareers] = useState([])

  const load = async () => {
    const data = await listCareers(token)
    setCareers(data)
  }

  const save = async (id, field, value) => {
    await updateCareer(id, { [field]: value }, token)
    load()
  }

  return (
    <div>
      <h2>Admin Careers</h2>
      <input placeholder="Token" value={token} onChange={(e) => setToken(e.target.value)} />
      <button onClick={load}>Load</button>
      {careers.map(c => (
        <div key={c.id}>
          <h4>{c.name}</h4>
          <label>Demand weight</label>
          <input type="number" defaultValue={c.market_demand_weight} onBlur={(e) => save(c.id, 'market_demand_weight', parseFloat(e.target.value))} />
        </div>
      ))}
    </div>
  )
}

export default AdminPage
