# Flock Energy – Urja Meter Ops REST API

## Overview

This project provides a clean REST API wrapper over the legacy Urja Meter Ops web application.

The original portal requires users to log in through a browser and manually navigate pages to retrieve smart meter information. This API automates authentication, session handling, data extraction, and exposes structured REST endpoints for external applications.

---


## Features

- FastAPI REST API
- Session-based authentication
- Automatic session management
- HTML parsing using BeautifulSoup
- JSON responses
- Swagger API Documentation
- OpenAPI Specification
- Modular architecture

---

## Tech Stack

- Python 3.10+
- FastAPI
- httpx
- BeautifulSoup4
- Pydantic
- Uvicorn

---

## Project Structure

```
flock-energy-api/
│
├── app/
│   ├── main.py
│   ├── client.py
│   ├── auth.py
│   ├── parser.py
│   ├── config.py
│   ├── models.py
│   └── utils.py
│
├── docs/
│   ├── PROTOCOL.md
│   └── REFLECTION.md
│
├── openapi.json
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone repository

```bash
git clone <repository-url>

cd flock-energy-api
```

Create virtual environment

```bash
python -m venv .venv
```

Activate

Windows

```bash
.venv\Scripts\activate
```

Install packages

```bash
pip install -r requirements.txt
```

Run application

```bash
python -m uvicorn app.main:app --reload
```

---

## API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

OpenAPI

```
http://127.0.0.1:8000/openapi.json
```

---

## Available Endpoints

| Method | Endpoint |
|----------|------------------------------|
| GET | / |
| GET | /health |
| POST | /api/v1/auth/login |
| GET | /api/v1/meters |
| GET | /api/v1/meters/{id} |
| GET | /api/v1/meters/{id}/consumption |
| GET | /api/v1/hierarchy |

---

## Assumptions

- Portal authentication uses session cookies.
- Session expiration can be detected using HTTP status codes or redirects.
- Meter information is available through HTML pages or internal API endpoints.

---

## Design Decisions

- FastAPI selected for automatic OpenAPI generation.
- httpx selected for session persistence.
- BeautifulSoup selected for HTML parsing.
- Modular architecture for maintainability.

---

## Trade-offs

- Focused on clean architecture rather than excessive optimization.
- Parsing logic separated from networking.
- Limited caching to keep implementation simple.

---

## Future Improvements

- Redis caching
- Docker deployment
- Better retry logic
- Async implementation
- Unit and integration tests
- Pagination
- Authentication middleware

---

## Reflection

See REFLECTION.md

---

## Protocol Analysis

See PROTOCOL.md
