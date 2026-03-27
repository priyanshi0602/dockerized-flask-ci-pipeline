# Dockerized Flask Application with CI Pipeline

A beginner-friendly DevOps project that demonstrates:
- Flask app development
- Docker containerization
- GitHub Actions CI automation

## Features
- Simple Flask web app
- Health check endpoint
- Dockerized for container deployment
- GitHub Actions CI pipeline for validation and Docker build

## Tech Stack
- Python
- Flask
- Docker
- GitHub Actions
- Git
- Linux basics

## Run Locally
```bash
pip install -r requirements.txt
python app.py
```

## Access the App
- Home: http://localhost:5000
- Health: http://localhost:5000/health

## Run with Docker
```bash
docker build -t dockerized-flask-ci-pipeline .
docker run -d -p 5000:5000 --name flask-ci-app dockerized-flask-ci-pipeline
```