import { Server } from 'socket.io'

export default function handler(req, res) {
  if (!res.socket.server.io) {
    const io = new Server(res.socket.server, { path: '/api/socket' })
    io.on('connection', (socket) => {
      socket.on('chat-message', (msg) => {
        socket.broadcast.emit('chat-message', msg)
      })
    })
    res.socket.server.io = io
  }
  res.end()
}