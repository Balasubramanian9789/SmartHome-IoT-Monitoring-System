# Demo Video Script (3-5 minutes)

## 0:00-0:20 Project Introduction

Narration:

"This is my Smart Home IoT Monitoring System, a software-only end-to-end IoT project built with Python, Flask, MQTT on HiveMQ Cloud, and a responsive JavaScript dashboard. It demonstrates telemetry simulation, real-time ingestion, REST APIs, and cloud deployment on Render and Netlify."

## 0:20-0:45 Repository Overview

Narration:

"The repository is organized into backend, frontend, docs, and screenshots. Backend contains Flask APIs, MQTT bridge, and simulator. Frontend includes dashboard UI and live charting. Docs cover architecture, API, installation, and deployment."

## 0:45-1:20 Running Sensor Simulator

Narration:

"I start the backend and simulator in separate terminals. The simulator continuously publishes temperature, humidity, fan, light, door, and motion data over MQTT."

## 1:20-1:50 MQTT Communication

Narration:

"Messages are published to HiveMQ Cloud topics and consumed by the backend subscriber. The backend updates an in-memory state model and serves clean JSON via REST."

## 1:50-2:30 Flask Backend APIs

Narration:

"Here are the key endpoints: health, latest telemetry, history, topic reference, MQTT status, and a control endpoint for fan, light, and door commands."

## 2:30-3:15 Dashboard Live Updates

Narration:

"The dashboard polls the API, updates cards and status pills, and plots temperature/humidity trend lines. The interface is responsive and designed for both desktop and mobile screens."

## 3:15-4:00 API Testing and Controls

Narration:

"When I click control buttons, the frontend sends POST requests to the backend. The backend publishes MQTT command topics, simulator receives them, and status updates flow back into the dashboard."

## 4:00-4:40 Deployment Walkthrough

Narration:

"The backend is deployed on Render using Gunicorn, and the frontend is deployed on Netlify as a static site. The dashboard can target the deployed backend by changing the API base URL field."

## 4:40-5:00 Closing

Narration:

"This project demonstrates architecture and implementation skills for embedded software and IoT-focused graduate applications, including protocol handling, cloud integration, API design, and frontend observability."
