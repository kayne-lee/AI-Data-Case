'use client'

import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts'
import { TrendingUp, TrendingDown, MapPin, DollarSign } from 'lucide-react'

interface MarketOverviewProps {
  data: any
}

export default function MarketOverview({ data }: MarketOverviewProps) {
  // Mock data for demonstration
  const priceData = [
    { region: 'Quebec', price: 2.04, change: 5.2, trend: 'up' },
    { region: 'Ontario', price: 2.05, change: 4.8, trend: 'up' }
  ]

  const productionData = [
    { region: 'Quebec', production: 16.5, efficiency: 94.2 },
    { region: 'Ontario', production: 30.2, efficiency: 91.8 }
  ]

  const marketShareData = [
    { name: 'Quebec', value: 35, color: '#3b82f6' },
    { name: 'Ontario', value: 65, color: '#10b981' }
  ]

  const feedCostData = [
    { feed: 'Corn', cost: 250, change: -2.1 },
    { feed: 'Soybeans', cost: 600, change: 1.5 },
    { feed: 'Wheat', cost: 300, change: 0.8 }
  ]

  return (
    <div className="space-y-6">
      {/* Price Overview */}
      <div className="card">
        <div className="flex items-center justify-between mb-4">
          <h3 className="text-lg font-semibold text-gray-900">Regional Price Analysis</h3>
          <div className="flex items-center space-x-1 text-sm text-green-600">
            <TrendingUp className="h-4 w-4" />
            <span>+5.0% avg</span>
          </div>
        </div>
        
        <div className="h-48">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={priceData}>
              <CartesianGrid strokeDasharray="3 3" className="opacity-30" />
              <XAxis dataKey="region" />
              <YAxis />
              <Tooltip 
                content={({ active, payload, label }) => {
                  if (active && payload && payload.length) {
                    const data = payload[0].payload
                    return (
                      <div className="bg-white p-3 border border-gray-200 rounded-lg shadow-lg">
                        <p className="font-medium text-gray-900">{label}</p>
                        <p className="text-sm text-blue-600">
                          Price: ${data.price.toFixed(2)}
                        </p>
                        <p className={`text-sm ${
                          data.change > 0 ? 'text-green-600' : 'text-red-600'
                        }`}>
                          Change: {data.change > 0 ? '+' : ''}{data.change}%
                        </p>
                      </div>
                    )
                  }
                  return null
                }}
              />
              <Bar dataKey="price" fill="#3b82f6" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Production & Market Share */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Production Efficiency */}
        <div className="card">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Production Efficiency</h3>
          <div className="space-y-3">
            {productionData.map((item) => (
              <div key={item.region} className="flex items-center justify-between">
                <div className="flex items-center space-x-2">
                  <MapPin className="h-4 w-4 text-gray-500" />
                  <span className="text-sm font-medium text-gray-700">{item.region}</span>
                </div>
                <div className="text-right">
                  <div className="text-sm font-semibold text-gray-900">
                    {item.efficiency}%
                  </div>
                  <div className="text-xs text-gray-500">
                    {item.production}M dozen
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Market Share */}
        <div className="card">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Market Share</h3>
          <div className="h-32">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={marketShareData}
                  cx="50%"
                  cy="50%"
                  innerRadius={30}
                  outerRadius={60}
                  dataKey="value"
                >
                  {marketShareData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Pie>
                <Tooltip 
                  content={({ active, payload }) => {
                    if (active && payload && payload.length) {
                      const data = payload[0].payload
                      return (
                        <div className="bg-white p-2 border border-gray-200 rounded shadow">
                          <p className="text-sm font-medium">{data.name}: {data.value}%</p>
                        </div>
                      )
                    }
                    return null
                  }}
                />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      {/* Feed Costs */}
      <div className="card">
        <div className="flex items-center justify-between mb-4">
          <h3 className="text-lg font-semibold text-gray-900">Feed Cost Analysis</h3>
          <div className="flex items-center space-x-1 text-sm text-gray-600">
            <DollarSign className="h-4 w-4" />
            <span>Per metric tonne</span>
          </div>
        </div>
        
        <div className="space-y-3">
          {feedCostData.map((feed) => (
            <div key={feed.feed} className="flex items-center justify-between">
              <span className="text-sm font-medium text-gray-700">{feed.feed}</span>
              <div className="flex items-center space-x-3">
                <span className="text-sm font-semibold text-gray-900">
                  ${feed.cost}
                </span>
                <span className={`text-xs px-2 py-1 rounded-full ${
                  feed.change > 0 
                    ? 'bg-red-100 text-red-800' 
                    : 'bg-green-100 text-green-800'
                }`}>
                  {feed.change > 0 ? '+' : ''}{feed.change}%
                </span>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Key Insights */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="card bg-gradient-to-br from-green-50 to-emerald-100 border-green-200">
          <div className="flex items-center space-x-2 mb-3">
            <TrendingUp className="h-5 w-5 text-green-600" />
            <h4 className="font-semibold text-green-800">Opportunities</h4>
          </div>
          <ul className="text-sm text-green-700 space-y-1">
            <li>• Rising prices in both regions</li>
            <li>• High production efficiency</li>
            <li>• Stable feed costs</li>
            <li>• Growing market demand</li>
          </ul>
        </div>

        <div className="card bg-gradient-to-br from-yellow-50 to-amber-100 border-yellow-200">
          <div className="flex items-center space-x-2 mb-3">
            <TrendingDown className="h-5 w-5 text-yellow-600" />
            <h4 className="font-semibold text-yellow-800">Watch Areas</h4>
          </div>
          <ul className="text-sm text-yellow-700 space-y-1">
            <li>• Monitor feed cost trends</li>
            <li>• Seasonal demand fluctuations</li>
            <li>• Production capacity limits</li>
            <li>• Market volatility</li>
          </ul>
        </div>
      </div>
    </div>
  )
}
