import asyncio
import json
from datetime import datetime
from typing import Dict, List, Optional, Any
from langchain_community.llms import OpenAI
from langchain_community.chat_models import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferMemory

class MarketIntelligenceReporter:
    def __init__(self):
        # Initialize with a mock LLM for demonstration
        # In production, you would use: ChatOpenAI(temperature=0.7, model_name="gpt-4")
        self.llm = None  # Mock LLM
        self.memory = ConversationBufferMemory()
        self.report_templates = self._initialize_templates()
        
    def _initialize_templates(self) -> Dict[str, str]:
        """Initialize report templates"""
        return {
            "market_analysis": """
            Based on the current market data, here's my analysis:

            📊 **MARKET OVERVIEW**
            - Current egg prices: {current_prices}
            - Price trend: {price_trend}
            - Production levels: {production_levels}
            - Feed cost pressure: {feed_pressure}

            🔍 **KEY INSIGHTS**
            {insights}

            💡 **STRATEGIC RECOMMENDATIONS**
            {recommendations}

            ⚠️ **RISK FACTORS**
            {risk_factors}

            📈 **OPPORTUNITIES**
            {opportunities}
            """,
            
            "decision_explanation": """
            **Decision Analysis: {decision_id}**

            **Action**: {action_type}
            **Confidence**: {confidence}%

            **Reasoning**:
            {reasoning}

            **Expected Impact**:
            {expected_impact}

            **Implementation Timeline**:
            {implementation_time}

            **Risk Assessment**:
            {risk_level} risk level

            **Business Context**:
            This decision aligns with our current market strategy of {strategy_alignment}. 
            The expected ROI is {expected_roi}% based on current market conditions.

            **Alternative Considerations**:
            {alternatives}
            """,
            
            "trend_analysis": """
            **Market Trend Analysis - {date}**

            **Price Trends**:
            {price_trends}

            **Production Trends**:
            {production_trends}

            **Demand Patterns**:
            {demand_patterns}

            **Seasonal Factors**:
            {seasonal_factors}

            **Market Volatility**:
            {volatility_analysis}

            **Forecast Outlook**:
            {forecast_outlook}
            """
        }
    
    async def generate_insights(self, query: str, market_data: Dict) -> Dict:
        """Generate GenAI-powered market insights"""
        try:
            print(f"🧠 Generating insights for query: {query}")
            
            # Analyze market data
            analysis = await self._analyze_market_data(market_data)
            
            # Generate response based on query type
            if "price" in query.lower():
                response = await self._generate_price_insights(analysis, query)
            elif "production" in query.lower():
                response = await self._generate_production_insights(analysis, query)
            elif "trend" in query.lower():
                response = await self._generate_trend_insights(analysis, query)
            elif "recommendation" in query.lower():
                response = await self._generate_recommendations(analysis, query)
            else:
                response = await self._generate_general_insights(analysis, query)
            
            # Store in memory for context
            self.memory.save_context(
                {"input": query},
                {"output": response}
            )
            
            return {
                "query": query,
                "insights": response,
                "analysis_data": analysis,
                "timestamp": datetime.now().isoformat(),
                "confidence": 0.85
            }
            
        except Exception as e:
            return {
                "error": str(e),
                "query": query,
                "timestamp": datetime.now().isoformat()
            }
    
    async def _analyze_market_data(self, market_data: Dict) -> Dict:
        """Analyze market data for insights"""
        analysis = {
            "current_prices": {},
            "price_trends": {},
            "production_levels": {},
            "feed_costs": {},
            "market_volatility": {},
            "seasonal_patterns": {},
            "risk_factors": [],
            "opportunities": []
        }
        
        # Analyze egg prices
        if "farm_prices" in market_data and "egg_prices" in market_data["farm_prices"]:
            egg_prices = market_data["farm_prices"]["egg_prices"]
            for geography in egg_prices:
                prices = egg_prices[geography]["prices"]
                if prices:
                    analysis["current_prices"][geography] = prices[-1]
                    
                    # Calculate trend
                    if len(prices) >= 3:
                        recent_avg = sum(prices[-3:]) / 3
                        previous_avg = sum(prices[-6:-3]) / 3 if len(prices) >= 6 else recent_avg
                        trend = ((recent_avg - previous_avg) / previous_avg) * 100
                        analysis["price_trends"][geography] = {
                            "trend_percentage": round(trend, 2),
                            "direction": "up" if trend > 0 else "down" if trend < 0 else "stable"
                        }
        
        # Analyze production levels
        if "egg_production" in market_data:
            production_data = market_data["egg_production"]["production"]
            if "Production of eggs in shell  3  (x 1,000)" in production_data:
                for geography in production_data["Production of eggs in shell  3  (x 1,000)"]:
                    values = production_data["Production of eggs in shell  3  (x 1,000)"][geography]["values"]
                    if values:
                        analysis["production_levels"][geography] = {
                            "current": values[-1],
                            "average": sum(values) / len(values),
                            "trend": "increasing" if len(values) > 1 and values[-1] > values[-2] else "decreasing"
                        }
        
        # Analyze feed costs
        if "farm_prices" in market_data and "feed_prices" in market_data["farm_prices"]:
            feed_prices = market_data["farm_prices"]["feed_prices"]
            for feed_type in feed_prices:
                analysis["feed_costs"][feed_type] = {}
                for geography in feed_prices[feed_type]:
                    prices = feed_prices[feed_type][geography]["prices"]
                    if prices:
                        analysis["feed_costs"][feed_type][geography] = {
                            "current": prices[-1],
                            "average": sum(prices) / len(prices),
                            "volatility": self._calculate_volatility(prices)
                        }
        
        # Identify risk factors and opportunities
        analysis["risk_factors"] = self._identify_risk_factors(analysis)
        analysis["opportunities"] = self._identify_opportunities(analysis)
        
        return analysis
    
    def _calculate_volatility(self, prices: List[float]) -> float:
        """Calculate price volatility"""
        if len(prices) < 2:
            return 0.0
        
        mean_price = sum(prices) / len(prices)
        variance = sum((price - mean_price) ** 2 for price in prices) / len(prices)
        return (variance ** 0.5) / mean_price if mean_price > 0 else 0.0
    
    def _identify_risk_factors(self, analysis: Dict) -> List[str]:
        """Identify risk factors from analysis"""
        risks = []
        
        # High price volatility
        for geography in analysis.get("price_trends", {}):
            if abs(analysis["price_trends"][geography]["trend_percentage"]) > 10:
                risks.append(f"High price volatility in {geography}")
        
        # High feed costs
        for feed_type in analysis.get("feed_costs", {}):
            for geography in analysis["feed_costs"][feed_type]:
                volatility = analysis["feed_costs"][feed_type][geography]["volatility"]
                if volatility > 0.2:
                    risks.append(f"High {feed_type} cost volatility in {geography}")
        
        # Declining production
        for geography in analysis.get("production_levels", {}):
            if analysis["production_levels"][geography]["trend"] == "decreasing":
                risks.append(f"Declining production in {geography}")
        
        return risks
    
    def _identify_opportunities(self, analysis: Dict) -> List[str]:
        """Identify opportunities from analysis"""
        opportunities = []
        
        # Rising prices
        for geography in analysis.get("price_trends", {}):
            if analysis["price_trends"][geography]["trend_percentage"] > 5:
                opportunities.append(f"Rising prices in {geography} - potential for increased revenue")
        
        # Stable production
        for geography in analysis.get("production_levels", {}):
            if analysis["production_levels"][geography]["trend"] == "increasing":
                opportunities.append(f"Growing production capacity in {geography}")
        
        # Low volatility
        low_volatility_regions = []
        for geography in analysis.get("price_trends", {}):
            if abs(analysis["price_trends"][geography]["trend_percentage"]) < 5:
                low_volatility_regions.append(geography)
        
        if low_volatility_regions:
            opportunities.append(f"Stable market conditions in {', '.join(low_volatility_regions)}")
        
        return opportunities
    
    async def _generate_price_insights(self, analysis: Dict, query: str) -> str:
        """Generate price-specific insights"""
        insights = []
        
        # Current price analysis
        if analysis["current_prices"]:
            insights.append("**Current Price Analysis:**")
            for geography, price in analysis["current_prices"].items():
                insights.append(f"- {geography}: ${price:.2f} per dozen")
        
        # Price trend analysis
        if analysis["price_trends"]:
            insights.append("\n**Price Trend Analysis:**")
            for geography, trend_data in analysis["price_trends"].items():
                direction = "📈" if trend_data["direction"] == "up" else "📉" if trend_data["direction"] == "down" else "➡️"
                insights.append(f"- {geography}: {direction} {trend_data['trend_percentage']:.1f}%")
        
        # Market volatility
        if analysis["market_volatility"]:
            insights.append("\n**Market Volatility:**")
            for geography, volatility in analysis["market_volatility"].items():
                risk_level = "High" if volatility > 0.15 else "Medium" if volatility > 0.08 else "Low"
                insights.append(f"- {geography}: {risk_level} volatility ({volatility:.1%})")
        
        return "\n".join(insights)
    
    async def _generate_production_insights(self, analysis: Dict, query: str) -> str:
        """Generate production-specific insights"""
        insights = []
        
        if analysis["production_levels"]:
            insights.append("**Production Analysis:**")
            for geography, prod_data in analysis["production_levels"].items():
                trend_emoji = "📈" if prod_data["trend"] == "increasing" else "📉" if prod_data["trend"] == "decreasing" else "➡️"
                insights.append(f"- {geography}: {trend_emoji} {prod_data['current']:,.0f} dozen (avg: {prod_data['average']:,.0f})")
        
        return "\n".join(insights)
    
    async def _generate_trend_insights(self, analysis: Dict, query: str) -> str:
        """Generate trend analysis insights"""
        insights = []
        
        insights.append("**Market Trend Analysis:**")
        
        # Overall market sentiment
        positive_trends = sum(1 for trend in analysis.get("price_trends", {}).values() if trend["direction"] == "up")
        total_trends = len(analysis.get("price_trends", {}))
        
        if total_trends > 0:
            sentiment = "Positive" if positive_trends > total_trends / 2 else "Negative" if positive_trends < total_trends / 2 else "Neutral"
            insights.append(f"- Overall Market Sentiment: {sentiment} ({positive_trends}/{total_trends} regions showing growth)")
        
        # Risk assessment
        if analysis["risk_factors"]:
            insights.append(f"\n- Risk Factors Identified: {len(analysis['risk_factors'])}")
            for risk in analysis["risk_factors"][:3]:  # Show top 3
                insights.append(f"  • {risk}")
        
        # Opportunities
        if analysis["opportunities"]:
            insights.append(f"\n- Opportunities Identified: {len(analysis['opportunities'])}")
            for opportunity in analysis["opportunities"][:3]:  # Show top 3
                insights.append(f"  • {opportunity}")
        
        return "\n".join(insights)
    
    async def _generate_recommendations(self, analysis: Dict, query: str) -> str:
        """Generate strategic recommendations"""
        recommendations = []
        
        recommendations.append("**Strategic Recommendations:**")
        
        # Price-based recommendations
        if analysis["price_trends"]:
            for geography, trend_data in analysis["price_trends"].items():
                if trend_data["direction"] == "up" and trend_data["trend_percentage"] > 5:
                    recommendations.append(f"• {geography}: Consider increasing production to capitalize on rising prices")
                elif trend_data["direction"] == "down" and trend_data["trend_percentage"] < -5:
                    recommendations.append(f"• {geography}: Consider cost optimization to maintain margins")
        
        # Production-based recommendations
        if analysis["production_levels"]:
            for geography, prod_data in analysis["production_levels"].items():
                if prod_data["trend"] == "increasing":
                    recommendations.append(f"• {geography}: Monitor capacity utilization and consider expansion")
                elif prod_data["trend"] == "decreasing":
                    recommendations.append(f"• {geography}: Investigate production efficiency and market demand")
        
        # Risk mitigation
        if analysis["risk_factors"]:
            recommendations.append(f"\n**Risk Mitigation:**")
            recommendations.append(f"• Implement hedging strategies for {len(analysis['risk_factors'])} identified risk factors")
            recommendations.append("• Consider diversifying supply sources to reduce volatility")
        
        # Opportunity capture
        if analysis["opportunities"]:
            recommendations.append(f"\n**Opportunity Capture:**")
            recommendations.append(f"• Act on {len(analysis['opportunities'])} identified opportunities")
            recommendations.append("• Consider strategic partnerships in high-growth regions")
        
        return "\n".join(recommendations)
    
    async def _generate_general_insights(self, analysis: Dict, query: str) -> str:
        """Generate general market insights"""
        insights = []
        
        insights.append("**Market Intelligence Summary:**")
        insights.append(f"Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        
        # Market overview
        if analysis["current_prices"]:
            avg_price = sum(analysis["current_prices"].values()) / len(analysis["current_prices"])
            insights.append(f"Average Egg Price: ${avg_price:.2f} per dozen")
        
        # Key metrics
        insights.append(f"\n**Key Metrics:**")
        insights.append(f"- Regions Analyzed: {len(analysis.get('current_prices', {}))}")
        insights.append(f"- Risk Factors: {len(analysis['risk_factors'])}")
        insights.append(f"- Opportunities: {len(analysis['opportunities'])}")
        
        # Market sentiment
        if analysis["price_trends"]:
            positive_trends = sum(1 for trend in analysis["price_trends"].values() if trend["direction"] == "up")
            total_trends = len(analysis["price_trends"])
            sentiment = "Bullish" if positive_trends > total_trends / 2 else "Bearish" if positive_trends < total_trends / 2 else "Neutral"
            insights.append(f"- Market Sentiment: {sentiment}")
        
        return "\n".join(insights)
    
    async def explain_decision(self, decision_id: str, agent_decisions: Dict) -> Dict:
        """Explain a specific agent decision using GenAI"""
        try:
            # Find the decision
            decision = None
            if "decisions" in agent_decisions:
                for d in agent_decisions["decisions"]:
                    if d.get("id") == decision_id:
                        decision = d
                        break
            
            if not decision:
                return {"error": "Decision not found"}
            
            # Generate explanation
            explanation = await self._generate_decision_explanation(decision)
            
            return {
                "decision_id": decision_id,
                "explanation": explanation,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {"error": str(e)}
    
    async def _generate_decision_explanation(self, decision: Dict) -> str:
        """Generate detailed explanation for a decision"""
        explanation_parts = []
        
        explanation_parts.append(f"**Decision Analysis: {decision.get('id', 'Unknown')}**")
        explanation_parts.append("")
        
        # Basic decision info
        explanation_parts.append(f"**Action Type:** {decision.get('action_type', 'Unknown')}")
        explanation_parts.append(f"**Confidence Level:** {decision.get('confidence', 0) * 100:.1f}%")
        explanation_parts.append(f"**Risk Level:** {decision.get('risk_level', 'Unknown')}")
        explanation_parts.append("")
        
        # Description and reasoning
        explanation_parts.append("**Description:**")
        explanation_parts.append(decision.get('description', 'No description available'))
        explanation_parts.append("")
        
        explanation_parts.append("**Reasoning:**")
        explanation_parts.append(decision.get('reasoning', 'No reasoning provided'))
        explanation_parts.append("")
        
        # Expected impact
        explanation_parts.append("**Expected Impact:**")
        explanation_parts.append(decision.get('expected_impact', 'No impact analysis available'))
        explanation_parts.append("")
        
        # Implementation details
        explanation_parts.append("**Implementation:**")
        explanation_parts.append(f"Timeline: {decision.get('implementation_time', 'Not specified')}")
        explanation_parts.append("")
        
        # Business context
        explanation_parts.append("**Business Context:**")
        explanation_parts.append("This decision is part of our autonomous market optimization strategy.")
        explanation_parts.append("It's designed to respond to current market conditions and optimize profitability.")
        explanation_parts.append("")
        
        # Success metrics
        explanation_parts.append("**Success Metrics:**")
        explanation_parts.append("- Revenue impact within expected range")
        explanation_parts.append("- Implementation completed on time")
        explanation_parts.append("- Risk level maintained within acceptable bounds")
        
        return "\n".join(explanation_parts)
