'use client'

import { useState, useEffect } from 'react'
import { 
  TrendingUp, 
  TrendingDown, 
  Activity, 
  Brain, 
  Zap, 
  BarChart3,
  AlertTriangle,
  CheckCircle,
  Clock,
  Target
} from 'lucide-react'
import DashboardHeader from './components/DashboardHeader'
import MetricCard from './components/MetricCard'
import PredictionChart from './components/PredictionChart'
import AgentDecisions from './components/AgentDecisions'
import GenAIChat from './components/GenAIChat'
import MarketOverview from './components/MarketOverview'
import { fetchMarketData, fetchPredictions, fetchAgentDecisions } from './lib/api'

export default function Dashboard() {
  const [marketData, setMarketData] = useState(null)
  const [predictions, setPredictions] = useState(null)
  const [agentDecisions, setAgentDecisions] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    loadDashboardData()
  }, [])

  const loadDashboardData = async () => {
    try {
      setLoading(true)
      const [market, pricePreds, decisions] = await Promise.all([
        fetchMarketData(),
        fetchPredictions('price', 6),
        fetchAgentDecisions()
      ])
      
      setMarketData(market)
      setPredictions(pricePreds)
      setAgentDecisions(decisions)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading AI Intelligence Suite...</p>
        </div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <AlertTriangle className="h-12 w-12 text-red-500 mx-auto" />
          <p className="mt-4 text-red-600">Error loading dashboard: {error}</p>
          <button 
            onClick={loadDashboardData}
            className="mt-4 btn-primary"
          >
            Retry
          </button>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <DashboardHeader />
      
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Key Metrics */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <MetricCard
            title="Current Egg Price"
            value="$2.04"
            change="+5.2%"
            trend="up"
            icon={TrendingUp}
            color="green"
          />
          <MetricCard
            title="Production Efficiency"
            value="94.2%"
            change="+2.1%"
            trend="up"
            icon={Activity}
            color="blue"
          />
          <MetricCard
            title="AI Confidence"
            value="87.5%"
            change="+3.2%"
            trend="up"
            icon={Brain}
            color="purple"
          />
          <MetricCard
            title="Active Decisions"
            value="12"
            change="+4"
            trend="up"
            icon={Zap}
            color="orange"
          />
        </div>

        {/* Main Content Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8 mb-8">
          {/* Market Overview */}
          <div className="lg:col-span-2">
            <MarketOverview data={marketData} />
          </div>

          {/* Agent Decisions */}
          <div className="lg:col-span-1">
            <AgentDecisions decisions={agentDecisions} />
          </div>
        </div>

        {/* Predictions and Charts */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8">
          <PredictionChart 
            title="Price Predictions"
            data={predictions}
            type="price"
          />
          <PredictionChart 
            title="Demand Forecast"
            data={predictions}
            type="demand"
          />
        </div>

        {/* GenAI Chat */}
        <div className="mb-8">
          <GenAIChat />
        </div>

        {/* Performance Metrics */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="card">
            <div className="flex items-center justify-between mb-4">
              <h3 className="text-lg font-semibold text-gray-900">Model Accuracy</h3>
              <CheckCircle className="h-5 w-5 text-green-500" />
            </div>
            <div className="space-y-2">
              <div className="flex justify-between">
                <span className="text-sm text-gray-600">Price Prediction</span>
                <span className="text-sm font-medium">94.2%</span>
              </div>
              <div className="flex justify-between">
                <span className="text-sm text-gray-600">Demand Forecast</span>
                <span className="text-sm font-medium">89.7%</span>
              </div>
              <div className="flex justify-between">
                <span className="text-sm text-gray-600">Supply Optimization</span>
                <span className="text-sm font-medium">91.3%</span>
              </div>
            </div>
          </div>

          <div className="card">
            <div className="flex items-center justify-between mb-4">
              <h3 className="text-lg font-semibold text-gray-900">Risk Assessment</h3>
              <AlertTriangle className="h-5 w-5 text-yellow-500" />
            </div>
            <div className="space-y-2">
              <div className="flex justify-between">
                <span className="text-sm text-gray-600">Market Volatility</span>
                <span className="text-sm font-medium text-yellow-600">Medium</span>
              </div>
              <div className="flex justify-between">
                <span className="text-sm text-gray-600">Feed Cost Pressure</span>
                <span className="text-sm font-medium text-green-600">Low</span>
              </div>
              <div className="flex justify-between">
                <span className="text-sm text-gray-600">Production Risk</span>
                <span className="text-sm font-medium text-green-600">Low</span>
              </div>
            </div>
          </div>

          <div className="card">
            <div className="flex items-center justify-between mb-4">
              <h3 className="text-lg font-semibold text-gray-900">System Status</h3>
              <div className="flex items-center">
                <div className="w-2 h-2 bg-green-500 rounded-full mr-2"></div>
                <span className="text-sm text-green-600">Online</span>
              </div>
            </div>
            <div className="space-y-2">
              <div className="flex justify-between">
                <span className="text-sm text-gray-600">Last Update</span>
                <span className="text-sm font-medium">2 min ago</span>
              </div>
              <div className="flex justify-between">
                <span className="text-sm text-gray-600">Uptime</span>
                <span className="text-sm font-medium">99.9%</span>
              </div>
              <div className="flex justify-between">
                <span className="text-sm text-gray-600">Data Quality</span>
                <span className="text-sm font-medium text-green-600">Excellent</span>
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  )
}
