import {useRouter} from 'next/router'
import dynamic from 'next/dynamic'
import axios from 'axios'
import {useState, useEffect} from 'react'
const Fetal3D = dynamic(()=>import('../../components/Fetal3D'), {ssr:false})

export default function WeekPage(){
  const router = useRouter()
  const {week} = router.query
  const [resp, setResp] = useState(null)

  async function sendResponse(){
    const res = await axios.post('http://localhost:8000/api/v1/fetal/response', {user_id:'demo', text:'قرأت قصة لطفلي الآن'})
    setResp(res.data)
  }

  return (
    <div style={{padding:20}}>
      <h2>تطور الجنين — الأسبوع {week}</h2>
      <div style={{display:'flex', gap:20}}>
        <div style={{flex:1}}>
          <Fetal3D mood={resp?.mood_label || 'neutral'} />
          <button onClick={sendResponse}>سماع استجابة الجنين</button>
          {resp && <div><strong>الحركة:</strong> {resp.movement}</div>}
        </div>
        <div style={{width:360}}>
          <FetalInfo week={parseInt(week||20)} />
        </div>
      </div>
    </div>
  )
}

function FetalInfo({week}){
  const [info, setInfo] = useState(null)
  useEffect(()=>{ axios.get(`http://localhost:8000/api/v1/fetal/development/${week}`).then(r=>setInfo(r.data)) },[])
  if(!info) return <div>جارٍ التحميل...</div>
  return <div>
    <p>طول تقريبي: {info.info.length_cm} سم</p>
    <p>ملاحظات: {info.info.notes}</p>
  </div>
}