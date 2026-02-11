📈 Signal Strategy Backend

A production-style FastAPI-based trading strategy engine built with clean architecture, background execution, and unit/integration tests.
This project simulates running option strategies like Delta Neutral Strategy with:

Strategy Engine (background thread execution)
PnL Calculation
Strategy Registry
REST APIs
Unit & Integration Tests
Docker Support

1.Tech Stack:

Python 3.11
FastAPI
PostgreSQL
SQLAlchemy
Pytest
Docker
Pydantic

2. Create Virtual Environment:
Windows
python -m venv venv
venv\Scripts\activate

3. Install Dependencies:
pip install -r requirements.txt

4. Configure Environment Variables:

Create a .env file in root directory:

ENVIRONMENT=dev
DEBUG=true


HOST=0.0.0.0
PORT=8000


DATABASE_URL=postgresql+psycopg2://postgres:password@localhost:5432/strategy_engine
DB_ECHO=false


LOG_LEVEL=INFO
MAX_CONCURRENT_STRATEGIES=5
STRATEGY_TICK_INTERVAL_SEC=2
MARKET_MODE=SIMULATOR

Database Setup
Create database manually:

CREATE DATABASE strategy_engine;

▶️ Run the Application
uvicorn app.main:app --reload

Server will start at:
http://127.0.0.1:8000

Run with Docker (Optional)
docker-compose up --build
if you are going to run with docker go to .env file edit the url line localhost as db

🧪 Run Tests
pytest -v

You should see:
6 passed


🧠 How It Works (Simple Explanation):

API receives request to start strategy
StrategyService calls SignalService
SignalService creates StrategyEngine
Engine runs in background thread
PnLCalculator calculates profit/loss
StrategyRegistry tracks running strategies

✅ Features:

Clean layered architecture
Background strategy execution
Dependency injection pattern
Strategy registry management
Unit & Integration test coverage
Dockerized setup
Industrial coding standards