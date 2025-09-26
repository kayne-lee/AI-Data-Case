'use client'

import { useState } from 'react'
import { 
  Zap, 
  Clock, 
  Target, 
  AlertTriangle, 
  CheckCircle, 
  ChevronRight,
  Brain,
  TrendingUp,
  Shield
} from 'lucide-react'

interface Decision {
  id: string
  action_type: string
  description: string
  confidence: number
  expected_impact: string
  implementation_time: string
  risk_level: string
  reasoning: string
  timestamp: string
}

interface AgentDecisionsProps {
  decisions: any
}

export default function AgentDecisions({ decisions }: AgentDecisionsProps) {
  const [selectedDecision, setSelectedDecision] = useState<Decision | null>(null)

  // Mock data for demonstration
  const mockDecisions: Decision[] = [
    {
      id: 'prod_adj_20241201_143022',
      action_type: 'increase_production',
      description: 'Increase production by 8% to meet rising demand',
      confidence: 0.85,
      expected_impact: '+12% revenue, +5% market share',
      implementation_time: '2-3 weeks',
      risk_level: 'low',
      reasoning: 'Demand-supply ratio indicates undersupply. Increasing production will capture additional market share.',
      timestamp: '2024-12-01T14:30:22Z'
    },
    {
      id: 'price_stabilize_20241201_142015',
      action_type: 'adjust_pricing',
      description: 'Implement dynamic pricing to stabilize market',
      confidence: 0.75,
      expected_impact: '+8% margin stability, -2% volatility',
      implementation_time: '1 week',
      risk_level: 'medium',
      reasoning: 'High price volatility requires dynamic pricing strategy to maintain profitability.',
      timestamp: '2024-12-01T14:20:15Z'
    },
    {
      id: 'feed_optimize_20241201_141530',
      action_type: 'optimize_feed',
      description: 'Optimize feed mix to reduce costs by 12%',
      confidence: 0.90,
      expected_impact: '+6% margin, -12% feed costs',
      implementation_time: '3-4 weeks',
      risk_level: 'low',
      reasoning: 'High feed costs require optimization of feed composition and sourcing.',
      timestamp: '2024-12-01T14:15:30Z'
    },
    {
      id: 'risk_hedge_20241201_140845',
      action_type: 'hedge_risk',
      description: 'Implement hedging strategy for feed costs and prices',
      confidence: 0.70,
      expected_impact: '+15% risk reduction, -2% opportunity cost',
      implementation_time: '2 weeks',
      risk_level: 'low',
      reasoning: 'High risk score indicates need for hedging to protect against market volatility.',
      timestamp: '2024-12-01T14:08:45Z'
    }
  ]

  const getRiskColor = (riskLevel: string) => {
    switch (riskLevel) {
      case 'low':
        return 'text-green-600 bg-green-100'
      case 'medium':
        return 'text-yellow-600 bg-yellow-100'
      case 'high':
        return 'text-red-600 bg-red-100'
      default:
        return 'text-gray-600 bg-gray-100'
    }
  }

  const getActionIcon = (actionType: string) => {
    switch (actionType) {
      case 'increase_production':
      case 'decrease_production':
        return <TrendingUp className="h-4 w-4" />
      case 'adjust_pricing':
        return <Target className="h-4 w-4" />
      case 'optimize_feed':
        return <Shield className="h-4 w-4" />
      case 'hedge_risk':
        return <AlertTriangle className="h-4 w-4" />
      default:
        return <Zap className="h-4 w-4" />
    }
  }

  const formatTimeAgo = (timestamp: string) => {
    const now = new Date()
    const time = new Date(timestamp)
    const diffInMinutes = Math.floor((now.getTime() - time.getTime()) / (1000 * 60))
    
    if (diffInMinutes < 1) return 'Just now'
    if (diffInMinutes < 60) return `${diffInMinutes}m ago`
    const diffInHours = Math.floor(diffInMinutes / 60)
    if (diffInHours < 24) return `${diffInHours}h ago`
    const diffInDays = Math.floor(diffInHours / 24)
    return `${diffInDays}d ago`
  }

  return (
    <div className="card">
      <div className="flex items-center justify-between mb-6">
        <div className="flex items-center space-x-2">
          <Brain className="h-5 w-5 text-purple-600" />
          <h3 className="text-lg font-semibold text-gray-900">AI Agent Decisions</h3>
        </div>
        <div className="flex items-center space-x-1 text-sm text-gray-500">
          <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
          <span>Active</span>
        </div>
      </div>

      <div className="space-y-3">
        {mockDecisions.map((decision) => (
          <div
            key={decision.id}
            className="p-4 border border-gray-200 rounded-lg hover:border-purple-300 hover:shadow-sm transition-all duration-200 cursor-pointer"
            onClick={() => setSelectedDecision(decision)}
          >
            <div className="flex items-start justify-between">
              <div className="flex items-start space-x-3 flex-1">
                <div className="flex-shrink-0 mt-1">
                  {getActionIcon(decision.action_type)}
                </div>
                <div className="flex-1 min-w-0">
                  <p className="text-sm font-medium text-gray-900 mb-1">
                    {decision.description}
                  </p>
                  <div className="flex items-center space-x-4 text-xs text-gray-500">
                    <div className="flex items-center space-x-1">
                      <Clock className="h-3 w-3" />
                      <span>{formatTimeAgo(decision.timestamp)}</span>
                    </div>
                    <div className="flex items-center space-x-1">
                      <Target className="h-3 w-3" />
                      <span>{(decision.confidence * 100).toFixed(0)}% confidence</span>
                    </div>
                  </div>
                </div>
              </div>
              <div className="flex items-center space-x-2">
                <span className={`px-2 py-1 rounded-full text-xs font-medium ${getRiskColor(decision.risk_level)}`}>
                  {decision.risk_level}
                </span>
                <ChevronRight className="h-4 w-4 text-gray-400" />
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Decision Detail Modal */}
      {selectedDecision && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
          <div className="bg-white rounded-lg max-w-2xl w-full max-h-[80vh] overflow-y-auto">
            <div className="p-6">
              <div className="flex items-center justify-between mb-4">
                <h3 className="text-lg font-semibold text-gray-900">Decision Details</h3>
                <button
                  onClick={() => setSelectedDecision(null)}
                  className="text-gray-400 hover:text-gray-600"
                >
                  ×
                </button>
              </div>

              <div className="space-y-4">
                <div>
                  <h4 className="text-sm font-medium text-gray-700 mb-2">Action</h4>
                  <p className="text-sm text-gray-900">{selectedDecision.description}</p>
                </div>

                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <h4 className="text-sm font-medium text-gray-700 mb-2">Confidence</h4>
                    <div className="flex items-center space-x-2">
                      <div className="w-full bg-gray-200 rounded-full h-2">
                        <div 
                          className="bg-blue-600 h-2 rounded-full" 
                          style={{ width: `${selectedDecision.confidence * 100}%` }}
                        ></div>
                      </div>
                      <span className="text-sm text-gray-600">
                        {(selectedDecision.confidence * 100).toFixed(0)}%
                      </span>
                    </div>
                  </div>

                  <div>
                    <h4 className="text-sm font-medium text-gray-700 mb-2">Risk Level</h4>
                    <span className={`px-2 py-1 rounded-full text-xs font-medium ${getRiskColor(selectedDecision.risk_level)}`}>
                      {selectedDecision.risk_level}
                    </span>
                  </div>
                </div>

                <div>
                  <h4 className="text-sm font-medium text-gray-700 mb-2">Expected Impact</h4>
                  <p className="text-sm text-gray-900">{selectedDecision.expected_impact}</p>
                </div>

                <div>
                  <h4 className="text-sm font-medium text-gray-700 mb-2">Implementation Time</h4>
                  <p className="text-sm text-gray-900">{selectedDecision.implementation_time}</p>
                </div>

                <div>
                  <h4 className="text-sm font-medium text-gray-700 mb-2">Reasoning</h4>
                  <p className="text-sm text-gray-900">{selectedDecision.reasoning}</p>
                </div>

                <div className="flex justify-end space-x-3 pt-4 border-t border-gray-200">
                  <button
                    onClick={() => setSelectedDecision(null)}
                    className="btn-secondary"
                  >
                    Close
                  </button>
                  <button className="btn-primary">
                    Execute Decision
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
