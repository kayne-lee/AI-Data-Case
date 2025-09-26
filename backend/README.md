# Backend - Egg&Y AI Intelligence Suite

FastAPI backend with LangChain for agentic AI and GenAI components.

## Quick Start

```bash
./start_backend.sh
```

## Manual Setup

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file (optional)
cp env.example .env

# Run server
python main.py
```

## Environment Variables

Create a `.env` file with:

```bash
# Optional: For full GenAI features
OPENAI_API_KEY=your_openai_api_key_here

# Backend Configuration
BACKEND_HOST=0.0.0.0
BACKEND_PORT=8000

# Development Mode
DEBUG=True
```

## API Endpoints

- **Health Check**: `GET /api/health`
- **Market Data**: `GET /api/market-data`
- **Price Predictions**: `POST /api/predictions/price`
- **Agent Decisions**: `POST /api/agent/decisions`
- **GenAI Insights**: `POST /api/genai/insights`

## Documentation

API documentation available at: http://localhost:8000/docs
