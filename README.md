![CI Pipeline](https://github.com/priyanshi0602/dockerized-flask-ci-pipeline/actions/workflows/ci.yml/badge.svg)

# 🐳 Dockerized Flask CI Pipeline

A simple Flask web application containerized with Docker and automatically tested using GitHub Actions CI.

## 🚀 Project Overview

This project demonstrates a basic DevOps workflow where a Flask application is:

- Developed using Python and Flask
- Containerized using Docker
- Automatically tested
- Validated for Python syntax
- Automatically built through GitHub Actions

## 🏗️ Architecture

```text
Developer
    │
    │ git push
    ▼
GitHub Repository
    │
    ▼
GitHub Actions
    │
    ├── Checkout Code
    │
    ├── Setup Python
    │
    ├── Install Dependencies
    │
    ├── Validate Python Syntax
    │
    ├── Run Automated Tests
    │
    └── Build Docker Image
            │
            ▼
        Docker Image

 🛠️ Technologies Used
Python
Flask
Docker
Git
GitHub
GitHub Actions
unittest