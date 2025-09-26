#!/bin/bash

# Egg&Y AI Intelligence Suite - Demo Startup Script
echo "🥚 Starting Egg&Y AI Intelligence Suite Demo..."
echo ""

# Check if data directory exists
if [ ! -d "data" ]; then
    echo "❌ Data directory not found. Please ensure CSV files are in the data/ directory."
    exit 1
fi

echo "✅ Prerequisites check passed!"
echo ""

# Start backend in background
echo "🚀 Starting backend server..."
cd backend
chmod +x start_backend.sh
./start_backend.sh &
BACKEND_PID=$!

# Wait for backend to start
echo "⏳ Waiting for backend to start..."
sleep 5

# Start frontend in background
echo "🌐 Starting frontend server..."
cd ../frontend
chmod +x start_frontend.sh
./start_frontend.sh &
FRONTEND_PID=$!

echo ""
echo "🎉 Demo is starting up!"
echo ""
echo "📊 Dashboard: http://localhost:3000"
echo "🔧 API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop the demo"

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Stopping demo..."
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    echo "✅ Demo stopped successfully!"
    exit 0
}

# Set trap to cleanup on script exit
trap cleanup SIGINT SIGTERM

# Wait for user to stop
wait
