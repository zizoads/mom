import {useEffect, useState} from 'react'
import io from 'socket.io-client'
let socket

export default function ChatPage(){
  const [msg, setMsg] = useState('')
  const [msgs, setMsgs] = useState([])

  useEffect(()=> {
    socket = io('http://localhost:8000')
    socket.on('connect', ()=> console.log('connected'))
    socket.on('chat-message', (m)=> setMsgs(prev=>[...prev,m]))
    return ()=> socket.disconnect()
  },[])

  function send(){
    socket.emit('chat-message', {user:'mother', text:msg})
    setMsg('')
  }

  return <div style={{padding:20}}>
    <h3>دردشة عائلية</h3>
    <div style={{height:300, overflow:'auto', border:'1px solid #eee', padding:8}}>
      {msgs.map((m,i)=> <div key={i}><b>{m.user}:</b> {m.text}</div>)}
    </div>
    <input value={msg} onChange={e=>setMsg(e.target.value)} />
    <button onClick={send}>أرسل</button>
  </div>
}