import {useState} from 'react';
import axios from 'axios';

export default function MoodWidget(){
  const [text,setText] = useState('');
  const [loading,setLoading] = useState(false);
  const [result,setResult] = useState(null);

  async function submit(){
    setLoading(true);
    try{
      const res = await axios.post('http://localhost:8000/api/v1/analyze/mood', {user_id:'demo', text});
      setResult(res.data);
    }catch(e){ setResult({error: e.message})}
    setLoading(false);
  }

  return (
    <div style={{border:'1px solid #ddd', padding:12}}>
      <h3>أدخل شعورك الآن</h3>
      <textarea value={text} onChange={e=>setText(e.target.value)} rows={4} style={{width:'100%'}} />
      <button onClick={submit} disabled={loading}>{loading? 'جارٍ...':'أرسل'}</button>
      {result && <div style={{marginTop:12}}>
        <h4>توصيات</h4>
        {result.recommendations?.map(r => <div key={r.id} style={{border:'1px solid #eee', padding:8, marginBottom:8}}>
          <strong>{r.title}</strong>
          <p>{r.description}</p>
          <small>المصدر: {r.provenance?.[0]?.source || r.source} — ESI: {r.esi}</small>
        </div>)}
      </div>}
    </div>
  )
}