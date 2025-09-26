'use client'

import { LucideIcon } from 'lucide-react'

interface MetricCardProps {
  title: string
  value: string
  change: string
  trend: 'up' | 'down' | 'stable'
  icon: LucideIcon
  color: 'green' | 'blue' | 'purple' | 'orange' | 'red'
}

const colorClasses = {
  green: 'from-green-50 to-emerald-100 border-green-200',
  blue: 'from-blue-50 to-indigo-100 border-blue-200',
  purple: 'from-purple-50 to-violet-100 border-purple-200',
  orange: 'from-orange-50 to-amber-100 border-orange-200',
  red: 'from-red-50 to-rose-100 border-red-200'
}

const iconColors = {
  green: 'text-green-600',
  blue: 'text-blue-600',
  purple: 'text-purple-600',
  orange: 'text-orange-600',
  red: 'text-red-600'
}

export default function MetricCard({ 
  title, 
  value, 
  change, 
  trend, 
  icon: Icon, 
  color 
}: MetricCardProps) {
  const isPositive = trend === 'up'
  const isNegative = trend === 'down'
  
  return (
    <div className={`metric-card bg-gradient-to-br ${colorClasses[color]}`}>
      <div className="flex items-center justify-between mb-4">
        <div className="flex items-center space-x-2">
          <Icon className={`h-5 w-5 ${iconColors[color]}`} />
          <h3 className="text-sm font-medium text-gray-700">{title}</h3>
        </div>
        <div className={`status-indicator ${
          isPositive ? 'status-success' : 
          isNegative ? 'status-error' : 
          'status-info'
        }`}>
          {isPositive && '↗'}
          {isNegative && '↘'}
          {trend === 'stable' && '→'}
        </div>
      </div>
      
      <div className="space-y-1">
        <div className="text-2xl font-bold text-gray-900">{value}</div>
        <div className={`text-sm font-medium ${
          isPositive ? 'text-green-600' : 
          isNegative ? 'text-red-600' : 
          'text-gray-600'
        }`}>
          {change} from last period
        </div>
      </div>
    </div>
  )
}
