# Complete Recommendation System with API

## Project Overview

This project implements a production-ready recommendation system using **Python, SQLite, SQLAlchemy, and Flask**. It integrates recommendation engine components including similarity calculation, candidate generation, weighted scoring, ranking, caching, evaluation metrics, and a REST API.

The system demonstrates how modern recommendation platforms generate personalized recommendations while supporting cold-start users, recommendation explanations, user feedback recording, and API-based access.

---

## Project Demo

**Demo Video:**  
👉 [Demo](https://drive.google.com/file/d/1wNjEcktJxOQViBizvklUZCUrik3P_LZ3/view?usp=sharing)

---

## Technologies Used

### Programming Language
- Python

### Frameworks & Libraries
- Flask
- SQLAlchemy
- Requests
- Faker

### Database
- SQLite

### Testing
- Pytest
- Coverage

### Version Control
- Git
- GitHub

---

## Features

### Data Layer
- SQLite database with normalized schema
- SQLAlchemy ORM
- Repository Pattern implementation
- Seed data generation

### Recommendation Engine
- Collaborative Filtering
- Content-Based Recommendation
- Popularity-Based Recommendation
- Hybrid Recommendation Strategy
- Candidate Generation
- Recommendation Ranking
- Weighted Recommendation Scoring
- Recommendation Explanations
- Cold Start Handling
- In-Memory Caching

### REST API
- Health Check Endpoint
- Recommendation Endpoint
- Feedback Submission Endpoint
- System Metrics Endpoint
- JSON Responses
- API Key Authentication
- Request Logging
- Request ID Generation
- Error Handling

### Evaluation
- Precision@K
- Recall@K
- NDCG@K

---

## Project Structure

```text
Complete-Recommendation-System-with-API_HiDevs/

├── api/
│   └── app.py
├── data/
│   ├── database.py
│   ├── models.py
│   └── repositories.py
├── engine/
│   ├── similarity.py
│   ├── candidate_gen.py
│   ├── scorer.py
│   ├── evaluator.py
│   └── orchestrator.py
├── scripts/
│   ├── seed_data.py
│   └── evaluate.py
├── tests/
│   ├── test_data.py
│   ├── test_engine.py
│   └── test_api.py
├── evaluation_report.md
├── postman_collection.json
├── recommendation.db
├── requirements.txt
└── README.md
```

---

## Installation

Install the required dependencies.

```bash
pip install -r requirements.txt
```

---

## Initialize Database

Create the database and seed it with sample data.

```bash
python -m scripts.seed_data
```

---

## Run the Application

Start the Flask REST API.

```bash
python -m api.app
```

The application runs on:

```
http://127.0.0.1:5000
```

---

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | API Home |
| GET | `/health` | Health Check |
| GET | `/metrics` | System Metrics |
| GET | `/recommend/<user_id>` | Get Recommendations |
| POST | `/feedback` | Submit Feedback |

### API Authentication

The recommendation and feedback endpoints require the following header:

```text
X-API-Key: hidevs123
```

---

## Running Tests

Run all project test modules.

```bash
python -m tests.test_data
python -m tests.test_engine
python -m tests.test_api
```

---

## Evaluation

Run the recommendation evaluation module.

```bash
python -m scripts.evaluate
```

The evaluation module implements recommendation quality metrics including:

- Precision@K
- Recall@K
- NDCG@K

---

## Sample Recommendation Request

```bash
curl -H "X-API-Key: hidevs123" http://127.0.0.1:5000/recommend/1
```

---

## Sample Feedback Request

```bash
curl -X POST http://127.0.0.1:5000/feedback \
-H "Content-Type: application/json" \
-H "X-API-Key: hidevs123" \
-d '{"user_id":1,"content_id":5,"rating":5}'
```

---

## Project Deliverables

- Complete Recommendation Engine
- SQLite Database
- Repository Pattern
- REST API
- Recommendation Evaluation
- Unit Tests
- Postman Collection
- Evaluation Report
- Documentation
- Demo Video

