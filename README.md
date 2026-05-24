# Live Chat App

A scalable real-time chat application built using FastAPI, WebSockets, Redis Pub/Sub, PostgreSQL, Docker, and Nginx.

---

# Features

- Real-time group chat
- Private messaging
- Typing indicators
- JWT Authentication
- Online users tracking
- Redis Pub/Sub for scalability
- WebSocket event validation
- WebSocket exception handling
- Rate limiting
- Ping/Pong heartbeat support
- Dockerized backend
- Nginx reverse proxy
- PostgreSQL database integration

---

# Tech Stack

## Backend

- Python
- FastAPI
- WebSockets
- SQLAlchemy
- PostgreSQL
- Redis

## Infrastructure

- Docker
- Docker Compose
- Nginx

## Authentication

- JWT Tokens

---

# Project Structure

```plaintext
app/
│
├── auth/
├── database/
├── websocket/
│   ├── handler/
│   │   ├── message.py
│   │   ├── private.py
│   │   ├── typing.py
│   │   └── dispatcher.py
│   │
│   ├── redis/
│   │   ├── client.py
│   │   ├── publisher.py
│   │   └── subscriber.py
│   │
│   ├── schemas/
│   ├── exceptions/
│   ├── manager.py
│   └── routes.py
│
├── models/
├── services/
└── main.py
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/live_chat_app.git

cd live_chat_app
```

---

# Create Environment File

Create `.env`

```env
DATABASE_URL=postgresql://postgres:password@db:5432/chat_db

SECRET_KEY=your_secret_key

REDIS_HOST=redis
REDIS_PORT=6379
```

---

# Run with Docker

```bash
docker compose up --build
```

---

# Backend Runs On

```plaintext
http://localhost:8000
```

---

# API Documentation

```plaintext
http://localhost:8000/docs
```

---

# WebSocket Connection

```plaintext
ws://localhost/ws/{room}?token=YOUR_JWT_TOKEN
```

Example:

```plaintext
ws://localhost/ws/general?token=eyJhbGc...
```

---

# WebSocket Events

## Message Event

```json
{
  "type": "message",
  "content": "Hello"
}
```

---

## Typing Event

```json
{
  "type": "typing"
}
```

---

## Stop Typing Event

```json
{
  "type": "stop_typing"
}
```

---

## Private Message Event

```json
{
  "type": "private_message",
  "receiver": "john",
  "content": "Hello"
}
```

---

# Redis Pub/Sub

Used for:

- distributing messages across instances
- scaling websocket connections
- private messaging delivery

---

# Docker Services

- Backend
- PostgreSQL
- Redis
- Nginx

---

# Future Improvements

- Message history pagination
- Read receipts
- Reconnect handling
- File uploads
- Notifications
- Kubernetes deployment
- CI/CD pipeline
- Monitoring & logging

---

# Learning Outcomes

This project covers:

- Real-time systems
- WebSocket architecture
- Backend scalability
- Redis Pub/Sub
- Docker networking
- Reverse proxy setup
- JWT authentication
- Production-ready backend concepts

---

# Author

Krishna Sharma

GitHub:

```plaintext
https://github.com/krishnasharma265
```
