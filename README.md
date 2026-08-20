Enterprise AI Platform
Overview

Enterprise AI Platform is a FastAPI-based backend service. It currently exposes basic health-check endpoints and structured logging, with support planned for PostgreSQL, Redis, a vector database, an LLM provider, and object storage as the platform grows.

Tech Stack
Python 3.14
FastAPI — web framework
Uvicorn — ASGI server
Pydantic / Pydantic Settings — data validation and environment-driven configuration
structlog — structured (JSON) logging
python-dotenv — local environment variable loading
pytest / httpx — testing
Project Structure
enterprise-ai-platform/
├── app/
│   ├── main.py                # FastAPI app entrypoint and routes
│   └── core/
│       ├── __init__.py
│       ├── logging.py         # structlog configuration
│       └── middleware.py      # request logging / correlation ID middleware
├── tests/
│   ├── __init__.py
│   └── test_health.py         # tests for health endpoints
├── requirements.txt
└── README.md
Local Setup
Clone the repository:
   git clone <repository-url>
   cd enterprise-ai-platform
Create and activate a virtual environment:
   python -m venv .venv
   .venv\Scripts\activate      # Windows
   source .venv/bin/activate   # macOS/Linux
Install dependencies:
   pip install fastapi uvicorn pydantic pydantic-settings python-dotenv pytest httpx structlog

Or, if a requirements.txt file is present:

   pip install -r requirements.txt
Environment Variables
Variable	Description	Default
LOG_LEVEL	Application log verbosity (DEBUG, INFO, WARNING, ERROR, CRITICAL)	INFO

Create a .env file in the project root to override defaults locally:

LOG_LEVEL=DEBUG
Running the Application

From the project root:

uvicorn app.main:app --reload

The API will be available at:

App: http://127.0.0.1:8000
Swagger UI: http://127.0.0.1:8000/docs
ReDoc: http://127.0.0.1:8000/redoc
Available Endpoints
Method	Path	Description
GET	/	Root endpoint / API info
GET	/health	Health check
Running Tests

From the project root:

pytest

For verbose output:

pytest -v