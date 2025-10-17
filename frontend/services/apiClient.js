import axios from 'axios'
const BASE = process.env.NEXT_PUBLIC_API || 'http://localhost:8000/api/v1'
export default {
  analyze: (text)=> axios.post(`${BASE}/analyze/mood`, {user_id:'demo', text}).then(r=>r.data),
  fetalInfo: (week)=> axios.get(`${BASE}/fetal/development/${week}`).then(r=>r.data),
  fetalResponse: (text)=> axios.post(`${BASE}/fetal/response`, {user_id:'demo', text}).then(r=>r.data)
}