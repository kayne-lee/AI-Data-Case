#!/bin/bash

# Egg&Y AI Intelligence Suite - Frontend Startup Script
echo "🌐 Starting Egg&Y AI Frontend Server..."

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is required but not installed."
    exit 1
fi

# Check if npm is installed
if ! command -v npm &> /dev/null; then
    echo "❌ npm is required but not installed."
    exit 1
fi

# Install dependencies if node_modules doesn't exist
if [ ! -d "node_modules" ]; then
    echo "📦 Installing frontend dependencies..."
    npm install
else
    echo "✅ Dependencies already installed"
fi

# Start the development server
echo "🚀 Starting Next.js development server..."
echo "📊 Dashboard will be available at: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop the server"

npm run dev
