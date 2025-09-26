#!/bin/bash

# Egg&Y AI Intelligence Suite - Backend Startup Script
echo "🚀 Starting Egg&Y AI Backend Server..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed."
    exit 1
fi

# Check if data directory exists
if [ ! -d "../data" ]; then
    echo "❌ Data directory not found. Please ensure CSV files are in the data/ directory."
    exit 1
fi

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "📝 Creating .env file from template..."
    cp env.example .env
    echo "✅ .env file created. You can edit it to add your OpenAI API key."
    echo "   For now, the system will run with mock GenAI responses."
else
    echo "✅ .env file already exists"
fi

# Create and activate virtual environment
echo "🐍 Setting up Python virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment already exists"
fi

# Activate virtual environment
source venv/bin/activate
echo "✅ Virtual environment activated (Python $(python --version))"

# Install dependencies
echo "📦 Installing backend dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Start the server
echo "🚀 Starting FastAPI server..."
echo "📊 API will be available at: http://localhost:8000"
echo "🔧 API documentation at: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop the server"

python main.py
