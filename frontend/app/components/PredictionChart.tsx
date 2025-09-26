'use client'

import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Area, AreaChart } from 'recharts'
import { TrendingUp, TrendingDown } from 'lucide-react'

interface PredictionChartProps {
  title: string
  data: any
  type: 'price' | 'demand' | 'supply'
}

export default function PredictionChart({ title, data, type }: PredictionChartProps) {
  // Mock data for demonstration
  const mockData = [
    { month: 'Jan', actual: 1.95, predicted: null, confidence: null },
    { month: 'Feb', actual: 2.01, predicted: null, confidence: null },
    { month: 'Mar', actual: 2.04, predicted: null, confidence: null },
    { month: 'Apr', actual: 2.02, predicted: null, confidence: null },
    { month: 'May', actual: 1.98, predicted: null, confidence: null },
    { month: 'Jun', actual: 2.04, predicted: 2.08, confidence: 0.85 },
    { month: 'Jul', actual: null, predicted: 2.12, confidence: 0.82 },
    { month: 'Aug', actual: null, predicted: 2.15, confidence: 0.78 },
    { month: 'Sep', actual: null, predicted: 2.18, confidence: 0.75 },
    { month: 'Oct', actual: null, predicted: 2.14, confidence: 0.72 },
    { month: 'Nov', actual: null, predicted: 2.09, confidence: 0.68 },
    { month: 'Dec', actual: null, predicted: 2.05, confidence: 0.65 }
  ]

  const getYAxisLabel = () => {
    switch (type) {
      case 'price':
        return 'Price ($/dozen)'
      case 'demand':
        return 'Demand (thousands)'
      case 'supply':
        return 'Supply (thousands)'
      default:
        return 'Value'
    }
  }

  const getTrend = () => {
    const recent = mockData.slice(-6)
    const predicted = recent.filter(d => d.predicted !== null)
    if (predicted.length < 2) return 'stable'
    
    const first = predicted[0].predicted
    const last = predicted[predicted.length - 1].predicted
    return last > first ? 'up' : last < first ? 'down' : 'stable'
  }

  const trend = getTrend()
  const isPositive = trend === 'up'
  const isNegative = trend === 'down'

  return (
    <div className="card">
      <div className="flex items-center justify-between mb-6">
        <h3 className="text-lg font-semibold text-gray-900">{title}</h3>
        <div className="flex items-center space-x-2">
          {isPositive && <TrendingUp className="h-4 w-4 text-green-500" />}
          {isNegative && <TrendingDown className="h-4 w-4 text-red-500" />}
          <span className={`text-sm font-medium ${
            isPositive ? 'text-green-600' : 
            isNegative ? 'text-red-600' : 
            'text-gray-600'
          }`}>
            {isPositive ? 'Rising' : isNegative ? 'Falling' : 'Stable'}
          </span>
        </div>
      </div>

      <div className="h-64">
        <ResponsiveContainer width="100%" height="100%">
          <AreaChart data={mockData}>
            <CartesianGrid strokeDasharray="3 3" className="opacity-30" />
            <XAxis 
              dataKey="month" 
              axisLine={false}
              tickLine={false}
              className="text-xs"
            />
            <YAxis 
              axisLine={false}
              tickLine={false}
              className="text-xs"
              label={{ value: getYAxisLabel(), angle: -90, position: 'insideLeft' }}
            />
            <Tooltip 
              content={({ active, payload, label }) => {
                if (active && payload && payload.length) {
                  const data = payload[0].payload
                  return (
                    <div className="bg-white p-3 border border-gray-200 rounded-lg shadow-lg">
                      <p className="font-medium text-gray-900">{label}</p>
                      {data.actual && (
                        <p className="text-sm text-blue-600">
                          Actual: ${data.actual.toFixed(2)}
                        </p>
                      )}
                      {data.predicted && (
                        <p className="text-sm text-green-600">
                          Predicted: ${data.predicted.toFixed(2)}
                        </p>
                      )}
                      {data.confidence && (
                        <p className="text-sm text-gray-500">
                          Confidence: {(data.confidence * 100).toFixed(0)}%
                        </p>
                      )}
                    </div>
                  )
                }
                return null
              }}
            />
            
            {/* Historical data */}
            <Area
              type="monotone"
              dataKey="actual"
              stroke="#3b82f6"
              fill="#3b82f6"
              fillOpacity={0.1}
              strokeWidth={2}
            />
            
            {/* Predicted data */}
            <Area
              type="monotone"
              dataKey="predicted"
              stroke="#10b981"
              fill="#10b981"
              fillOpacity={0.1}
              strokeWidth={2}
              strokeDasharray="5 5"
            />
          </AreaChart>
        </ResponsiveContainer>
      </div>

      {/* Prediction Summary */}
      <div className="mt-4 grid grid-cols-3 gap-4 text-center">
        <div>
          <div className="text-2xl font-bold text-gray-900">
            {mockData[mockData.length - 1].predicted?.toFixed(2) || 'N/A'}
          </div>
          <div className="text-xs text-gray-500">Next Month</div>
        </div>
        <div>
          <div className="text-2xl font-bold text-gray-900">
            {mockData[mockData.length - 3].predicted?.toFixed(2) || 'N/A'}
          </div>
          <div className="text-xs text-gray-500">3 Months</div>
        </div>
        <div>
          <div className="text-2xl font-bold text-gray-900">
            {mockData[mockData.length - 6].predicted?.toFixed(2) || 'N/A'}
          </div>
          <div className="text-xs text-gray-500">6 Months</div>
        </div>
      </div>
    </div>
  )
}
