# Real-Time Event Streaming Platform

A backend system that enables **real-time event delivery** to multiple clients using **WebSockets** and **Redis Pub/Sub**, built with **FastAPI** and fully containerized using **Docker**.

This project demonstrates how to design and implement a scalable, asynchronous, real-time streaming architecture.

---

## 🚀 Features

- Real-time event streaming using WebSockets
- Redis Pub/Sub for event broadcasting
- Asynchronous FastAPI backend
- Supports multiple concurrent WebSocket clients
- Dockerized setup with Docker Compose
- Health check endpoint for monitoring

---

## 🧱 Tech Stack

- **Backend Framework:** FastAPI (Python)
- **Real-time Communication:** WebSockets
- **Message Broker:** Redis (Pub/Sub)
- **Containerization:** Docker & Docker Compose

---

## 🏗️ Architecture Overview

The system follows a publish–subscribe model:

1. Clients establish a WebSocket connection with the server.
2. Events are published through an HTTP API.
3. The API publishes events to a Redis channel.
4. A background Redis subscriber listens for new events.
5. Incoming events are broadcast to all connected WebSocket clients in real time.

