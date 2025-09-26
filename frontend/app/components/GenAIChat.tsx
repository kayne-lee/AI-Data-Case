'use client'

import { useState, useRef, useEffect } from 'react'
import { Send, Bot, User, Loader2, Brain, Sparkles } from 'lucide-react'

interface Message {
  id: string
  type: 'user' | 'ai'
  content: string
  timestamp: Date
}

export default function GenAIChat() {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: '1',
      type: 'ai',
      content: 'Hello! I\'m your AI Market Intelligence Assistant. I can help you understand market trends, explain agent decisions, and provide strategic insights. What would you like to know?',
      timestamp: new Date()
    }
  ])
  const [input, setInput] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const messagesEndRef = useRef<HTMLDivElement>(null)

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!input.trim() || isLoading) return

    const userMessage: Message = {
      id: Date.now().toString(),
      type: 'user',
      content: input,
      timestamp: new Date()
    }

    setMessages(prev => [...prev, userMessage])
    setInput('')
    setIsLoading(true)

    try {
      // Simulate AI response
      const aiResponse = await generateAIResponse(input)
      const aiMessage: Message = {
        id: (Date.now() + 1).toString(),
        type: 'ai',
        content: aiResponse,
        timestamp: new Date()
      }
      
      setTimeout(() => {
        setMessages(prev => [...prev, aiMessage])
        setIsLoading(false)
      }, 1500)
    } catch (error) {
      console.error('Error generating response:', error)
      setIsLoading(false)
    }
  }

  const generateAIResponse = async (query: string): Promise<string> => {
    // Mock AI responses based on query content
    const lowerQuery = query.toLowerCase()
    
    if (lowerQuery.includes('price') || lowerQuery.includes('pricing')) {
      return `**Egg Price Analysis:**

Current market prices are showing a positive trend with Quebec at $2.04/dozen and Ontario at $2.05/dozen. 

**Key Insights:**
- Prices have increased 5.2% over the last quarter
- Feed cost pressure is moderate, contributing to price stability
- Seasonal factors suggest continued growth through Q1 2025

**Recommendations:**
- Consider implementing dynamic pricing strategies
- Monitor feed cost trends closely
- Prepare for potential price volatility in spring months

Would you like me to dive deeper into any specific aspect of pricing?`
    }
    
    if (lowerQuery.includes('production') || lowerQuery.includes('supply')) {
      return `**Production & Supply Analysis:**

Our production efficiency is currently at 94.2%, which is above industry average.

**Current Status:**
- Quebec: 8,120k layers producing 16.5M dozen eggs
- Ontario: 13.7k layers producing 30.2M dozen eggs
- Overall efficiency up 2.1% from last period

**Optimization Opportunities:**
- Feed conversion ratios can be improved by 8%
- Seasonal production adjustments needed
- Interprovincial trade optimization potential

**AI Recommendations:**
- Increase production by 8% to meet rising demand
- Implement feed optimization strategies
- Consider capacity expansion in high-efficiency regions

Would you like specific recommendations for any region?`
    }
    
    if (lowerQuery.includes('risk') || lowerQuery.includes('volatility')) {
      return `**Risk Assessment & Market Volatility:**

**Current Risk Profile:**
- Market Volatility: Medium (0.12 coefficient)
- Feed Cost Pressure: Low
- Production Risk: Low
- Overall Risk Score: 0.3/1.0

**Identified Risk Factors:**
- Potential feed cost increases in Q2 2025
- Seasonal demand fluctuations
- Supply chain disruptions

**Mitigation Strategies:**
- Implement hedging for feed costs
- Diversify supply sources
- Maintain production flexibility

**AI Agent Actions:**
- Risk hedging strategy activated
- Dynamic pricing implemented
- Production adjustments scheduled

The system is currently managing risks effectively. Would you like details on any specific risk factor?`
    }
    
    if (lowerQuery.includes('decision') || lowerQuery.includes('agent')) {
      return `**AI Agent Decision Analysis:**

Our autonomous agent has made 12 active decisions in the last 24 hours with an 87.5% success rate.

**Recent Key Decisions:**
1. **Production Increase (8%)** - High confidence, low risk
2. **Dynamic Pricing Implementation** - Medium confidence, medium risk  
3. **Feed Optimization** - High confidence, low risk
4. **Risk Hedging Strategy** - Medium confidence, low risk

**Decision Quality Metrics:**
- Average Confidence: 85%
- Risk Management: Excellent
- Implementation Success: 92%
- ROI Impact: +12% average

**Next Actions Planned:**
- Monitor Q1 2025 demand patterns
- Adjust pricing for spring season
- Optimize interprovincial trade flows

Would you like me to explain any specific decision in detail?`
    }
    
    if (lowerQuery.includes('forecast') || lowerQuery.includes('prediction')) {
      return `**Market Forecast & Predictions:**

**6-Month Price Forecast:**
- Current: $2.04/dozen
- 3 months: $2.12/dozen (+3.9%)
- 6 months: $2.18/dozen (+6.9%)

**Demand Projections:**
- Q1 2025: +8% increase expected
- Seasonal peak in March-April
- Steady growth through summer

**Supply Outlook:**
- Production capacity: 95% utilization
- Feed costs: Stable to slightly increasing
- Efficiency improvements: +5% expected

**Confidence Levels:**
- Price predictions: 94.2% accuracy
- Demand forecast: 89.7% accuracy
- Supply optimization: 91.3% accuracy

**Key Assumptions:**
- Normal weather patterns
- Stable feed costs
- No major market disruptions

Would you like scenario analysis for different market conditions?`
    }
    
    // Default response
    return `I understand you're asking about "${query}". 

Based on our current market data and AI analysis, here's what I can tell you:

**Market Overview:**
- Strong performance across all key metrics
- AI systems operating at optimal efficiency
- Multiple opportunities for growth identified

**Available Analysis:**
- Price trends and forecasting
- Production optimization
- Risk assessment
- Agent decision explanations
- Market predictions

Could you be more specific about what aspect you'd like me to focus on? I can provide detailed insights on pricing, production, risks, or any other market factors.`
  }

  const quickQuestions = [
    "What are the current egg prices?",
    "How is production performing?",
    "What risks should I be aware of?",
    "Explain the latest AI decisions",
    "What's the market forecast?"
  ]

  return (
    <div className="card">
      <div className="flex items-center space-x-2 mb-6">
        <Brain className="h-5 w-5 text-purple-600" />
        <h3 className="text-lg font-semibold text-gray-900">AI Market Intelligence</h3>
        <div className="flex items-center space-x-1 text-sm text-green-600">
          <Sparkles className="h-4 w-4" />
          <span>Powered by GenAI</span>
        </div>
      </div>

      {/* Quick Questions */}
      <div className="mb-4">
        <p className="text-sm text-gray-600 mb-2">Quick questions:</p>
        <div className="flex flex-wrap gap-2">
          {quickQuestions.map((question, index) => (
            <button
              key={index}
              onClick={() => setInput(question)}
              className="px-3 py-1 text-xs bg-gray-100 hover:bg-gray-200 text-gray-700 rounded-full transition-colors duration-200"
            >
              {question}
            </button>
          ))}
        </div>
      </div>

      {/* Messages */}
      <div className="h-64 overflow-y-auto border border-gray-200 rounded-lg p-4 mb-4">
        <div className="space-y-4">
          {messages.map((message) => (
            <div
              key={message.id}
              className={`flex ${message.type === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              <div className={`flex space-x-2 max-w-[80%] ${
                message.type === 'user' ? 'flex-row-reverse space-x-reverse' : ''
              }`}>
                <div className={`flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center ${
                  message.type === 'user' 
                    ? 'bg-blue-500 text-white' 
                    : 'bg-purple-500 text-white'
                }`}>
                  {message.type === 'user' ? (
                    <User className="h-4 w-4" />
                  ) : (
                    <Bot className="h-4 w-4" />
                  )}
                </div>
                <div className={`px-3 py-2 rounded-lg ${
                  message.type === 'user'
                    ? 'bg-blue-500 text-white'
                    : 'bg-gray-100 text-gray-900'
                }`}>
                  <div className="text-sm whitespace-pre-wrap">{message.content}</div>
                  <div className={`text-xs mt-1 ${
                    message.type === 'user' ? 'text-blue-100' : 'text-gray-500'
                  }`}>
                    {message.timestamp.toLocaleTimeString()}
                  </div>
                </div>
              </div>
            </div>
          ))}
          
          {isLoading && (
            <div className="flex justify-start">
              <div className="flex space-x-2">
                <div className="flex-shrink-0 w-8 h-8 rounded-full bg-purple-500 text-white flex items-center justify-center">
                  <Bot className="h-4 w-4" />
                </div>
                <div className="px-3 py-2 rounded-lg bg-gray-100">
                  <div className="flex items-center space-x-2">
                    <Loader2 className="h-4 w-4 animate-spin" />
                    <span className="text-sm text-gray-600">AI is thinking...</span>
                  </div>
                </div>
              </div>
            </div>
          )}
          
          <div ref={messagesEndRef} />
        </div>
      </div>

      {/* Input Form */}
      <form onSubmit={handleSubmit} className="flex space-x-2">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Ask me anything about the market..."
          className="flex-1 px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-purple-500 focus:border-transparent"
          disabled={isLoading}
        />
        <button
          type="submit"
          disabled={!input.trim() || isLoading}
          className="px-4 py-2 bg-purple-600 text-white rounded-lg hover:bg-purple-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors duration-200"
        >
          <Send className="h-4 w-4" />
        </button>
      </form>
    </div>
  )
}
