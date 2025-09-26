from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
from typing import Dict, List, Optional
import asyncio
from pathlib import Path
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# LangChain imports
from langchain_community.llms import OpenAI
from langchain_community.chat_models import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage
from langchain.agents import Tool, AgentExecutor, create_react_agent
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferMemory

# ML imports
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, r2_score
import joblib

# Data processing
from data_processor import DataProcessor
from ml_models import PricePredictor, DemandForecaster, SupplyOptimizer
from agentic_system import EggMarketOrchestrator
from genai_reporter import MarketIntelligenceReporter

app = FastAPI(title="Egg&Y AI Intelligence Suite", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Environment variables
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
DEBUG = os.getenv("DEBUG", "False").lower() == "true"

# Initialize components
data_processor = DataProcessor()
price_predictor = PricePredictor()
demand_forecaster = DemandForecaster()
supply_optimizer = SupplyOptimizer()
market_orchestrator = EggMarketOrchestrator()
intelligence_reporter = MarketIntelligenceReporter()

# Global data storage
market_data = {}
predictions = {}
agent_decisions = {}

@app.on_event("startup")
async def startup_event():
    """Initialize data and models on startup"""
    try:
        print("🚀 Initializing Egg&Y AI Intelligence Suite...")
        
        # Check for OpenAI API key
        if not OPENAI_API_KEY:
            print("⚠️  Warning: OPENAI_API_KEY not found. GenAI features will use mock responses.")
            print("   To enable full GenAI features, set OPENAI_API_KEY in your .env file")
        
        # Load and process data
        global market_data
        market_data = await data_processor.load_all_data()
        
        # Train models
        await price_predictor.train(market_data)
        await demand_forecaster.train(market_data)
        await supply_optimizer.train(market_data)
        
        # Initialize orchestrator
        await market_orchestrator.initialize(market_data)
        
        print("✅ All systems initialized successfully!")
        print(f"📊 Dashboard: http://localhost:3000")
        print(f"🔧 API Docs: http://localhost:8000/docs")
        
    except Exception as e:
        print(f"❌ Error during startup: {str(e)}")
        if DEBUG:
            raise
        else:
            print("⚠️  Continuing with limited functionality...")

@app.get("/")
async def root():
    return {"message": "Egg&Y AI Intelligence Suite API", "status": "running"}

@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.get("/api/market-data")
async def get_market_data():
    """Get current market data"""
    try:
        return {
            "status": "success",
            "data": market_data,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/predictions/price")
async def predict_egg_prices(months_ahead: int = 6):
    """Predict egg prices for the next N months"""
    try:
        predictions = await price_predictor.predict(months_ahead)
        return {
            "status": "success",
            "predictions": predictions,
            "model_accuracy": price_predictor.get_accuracy(),
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/predictions/demand")
async def predict_demand(months_ahead: int = 6):
    """Predict demand for the next N months"""
    try:
        predictions = await demand_forecaster.predict(months_ahead)
        return {
            "status": "success",
            "predictions": predictions,
            "model_accuracy": demand_forecaster.get_accuracy(),
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/predictions/supply")
async def predict_supply(months_ahead: int = 6):
    """Predict supply for the next N months"""
    try:
        predictions = await supply_optimizer.predict(months_ahead)
        return {
            "status": "success",
            "predictions": predictions,
            "model_accuracy": supply_optimizer.get_accuracy(),
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/agent/decisions")
async def get_agent_decisions():
    """Get autonomous agent decisions"""
    try:
        decisions = await market_orchestrator.get_current_decisions()
        return {
            "status": "success",
            "decisions": decisions,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/agent/execute")
async def execute_agent_cycle():
    """Execute one cycle of the autonomous agent"""
    try:
        results = await market_orchestrator.run_autonomous_cycle()
        return {
            "status": "success",
            "results": results,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/genai/insights")
async def get_genai_insights(query: str):
    """Get GenAI-powered market insights"""
    try:
        insights = await intelligence_reporter.generate_insights(query, market_data)
        return {
            "status": "success",
            "insights": insights,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/genai/explain")
async def explain_decision(decision_id: str):
    """Get GenAI explanation for a specific decision"""
    try:
        explanation = await intelligence_reporter.explain_decision(decision_id, agent_decisions)
        return {
            "status": "success",
            "explanation": explanation,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/dashboard/metrics")
async def get_dashboard_metrics():
    """Get key metrics for dashboard"""
    try:
        metrics = await data_processor.calculate_key_metrics()
        return {
            "status": "success",
            "metrics": metrics,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/analytics/trends")
async def get_market_trends():
    """Get market trend analysis"""
    try:
        trends = await data_processor.analyze_trends()
        return {
            "status": "success",
            "trends": trends,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
