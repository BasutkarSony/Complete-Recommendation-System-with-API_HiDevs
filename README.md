# Complete Recommendation System with API

## Project Overview

This project implements a production-ready recommendation system using **Python, Flask, SQLAlchemy, and SQLite**. It combines multiple recommendation techniques including collaborative filtering, content-based filtering, popularity-based recommendations, and weighted ranking to generate personalized recommendations.

The system follows a modular architecture with a Repository Pattern, REST API, recommendation engine, evaluation metrics, automated testing, and environment-based configuration.

---

## Project Demo

**Demo Video:**  
👉 [Demo](https://drive.google.com/file/d/1wNjEcktJxOQViBizvklUZCUrik3P_LZ3/view?usp=sharing)

---

## Technologies Used

### Programming Language
- Python 3.12

### Frameworks & Libraries
- Flask
- SQLAlchemy
- Requests
- Faker
- python-dotenv

### Database
- SQLite

### Testing
- Pytest
- Coverage

### DevOps
- Docker

### Version Control
- Git
- GitHub

---

## Features

### Data Layer
- SQLite database
- SQLAlchemy ORM
- Repository Pattern
- Seed data generation

### Recommendation Engine
- Collaborative Filtering
- Content-Based Recommendation
- Popularity-Based Recommendation
- Hybrid Recommendation Strategy
- Candidate Generation
- Weighted Recommendation Scoring
- Recommendation Ranking
- Recommendation Explanations
- Cold Start Handling
- In-Memory Caching

### REST API
- Home Endpoint
- Health Check Endpoint
- Recommendation Endpoint
- Feedback Endpoint
- Metrics Endpoint
- API Key Authentication
- Request Logging
- Request ID Generation
- JSON Responses
- Error Handling

### Evaluation
- Precision@K
- Recall@K
- NDCG@K

### Additional Features
- Automated Unit Testing
- Docker Support
- Environment Configuration (.env)

---

## Project Structure

```text
Complete-Recommendation-System-with-API_HiDevs/

├── api/
│   ├── __init__.py
│   └── app.py
├── data/
│   ├── database.py
│   ├── models.py
│   └── repositories.py
├── engine/
│   ├── candidate_gen.py
│   ├── evaluator.py
│   ├── orchestrator.py
│   ├── scorer.py
│   └── similarity.py
├── scripts/
│   ├── evaluate.py
│   └── seed_data.py
├── tests/
│   ├── test_api.py
│   ├── test_data.py
│   └── test_engine.py
├── Dockerfile
├── .env.example
├── evaluation_report.md
├── postman_collection.json
├── recommendation.db
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/BasutkarSony/Complete-Recommendation-System-with-API_HiDevs.git

cd Complete-Recommendation-System-with-API_HiDevs
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Configuration

Create a `.env` file using the example configuration.

```bash
cp .env.example .env
```

Example:

```text
API_KEY=hidevs123
FLASK_ENV=development
PORT=5000
```

---

## Initialize Database

Generate and seed the SQLite database.

```bash
python -m scripts.seed_data
```

---

## Run the Application

Start the Flask REST API.

```bash
python -m api.app
```

The application runs at:

```
http://127.0.0.1:5000
```

---

## Docker

Build the Docker image:

```bash
docker build -t recommendation-api .
```

Run the container:

```bash
docker run -p 5000:5000 recommendation-api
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

Protected endpoints require the following header:

```text
X-API-Key: hidevs123
```

---

## Running Tests
The project includes 33 automated tests covering the REST API, data layer, and recommendation engine. The current test suite passes all 33 tests successfully.


Run all automated tests:

```bash
python -m pytest -v
```

Run individual test suites:

```bash
python -m pytest tests/test_data.py -v
python -m pytest tests/test_engine.py -v
python -m pytest tests/test_api.py -v
```

---

## Evaluation

Run the evaluation module:

```bash
python -m scripts.evaluate
```

Implemented metrics:

- Precision@K
- Recall@K
- NDCG@K

---

## Project Verification

Run the recommendation engine:

```bash
python -m engine.orchestrator
```

Run the API:

```bash
python -m api.app
```

Health Check:

```bash
curl http://127.0.0.1:5000/health
```

Metrics:

```bash
curl http://127.0.0.1:5000/metrics
```

Recommendations:

```bash
curl -H "X-API-Key: hidevs123" http://127.0.0.1:5000/recommend/1
```

Submit Feedback:

```bash
curl -X POST http://127.0.0.1:5000/feedback \
-H "Content-Type: application/json" \
-H "X-API-Key: hidevs123" \
-d '{"user_id":1,"content_id":20,"rating":5}'
```

---

## Project Deliverables

- Complete Recommendation Engine
- REST API
- SQLite Database
- Repository Pattern
- Recommendation Evaluation
- Automated Unit Tests
- Docker Configuration
- Environment Configuration
- Postman Collection
- Evaluation Report
- Documentation
- Demo Video