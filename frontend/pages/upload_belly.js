import {useState} from 'react'
import axios from 'axios'

export default function UploadBelly(){
  const [file,setFile] = useState(null)
  const [preview,setPreview] = useState(null)
  async function onChange(e){
    const f = e.target.files[0]
    setFile(f)
    setPreview(URL.createObjectURL(f))
  }
  async function upload(){
    const form = new FormData()
    form.append('user_id','demo')
    form.append('image', file)
    const res = await axios.post('http://localhost:8000/api/v1/upload/belly', form, {headers:{'Content-Type':'multipart/form-data'}})
    alert('تم الرفع')
  }
  return (
    <div style={{padding:20}}>
      <h3>التقاط صورة بطن الحمل</h3>
      <input type="file" accept="image/*" onChange={onChange} />
      {preview && <div><img src={preview} style={{maxWidth:300}} /></div>}
      <button onClick={upload} disabled={!file}>رفع</button>
    </div>
  )
}