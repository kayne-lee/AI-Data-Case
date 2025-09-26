import asyncio
import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
import numpy as np
from dataclasses import dataclass
from enum import Enum

class ActionType(Enum):
    INCREASE_PRODUCTION = "increase_production"
    DECREASE_PRODUCTION = "decrease_production"
    ADJUST_PRICING = "adjust_pricing"
    OPTIMIZE_FEED = "optimize_feed"
    HEDGE_RISK = "hedge_risk"
    TRADE_OPTIMIZATION = "trade_optimization"

@dataclass
class AgentDecision:
    id: str
    action_type: ActionType
    description: str
    confidence: float
    expected_impact: str
    implementation_time: str
    risk_level: str
    reasoning: str
    timestamp: datetime

class EggMarketOrchestrator:
    def __init__(self):
        self.decisions_history = []
        self.current_market_state = {}
        self.performance_metrics = {}
        self.is_initialized = False
        
    async def initialize(self, market_data: Dict):
        """Initialize the orchestrator with market data"""
        try:
            print("🤖 Initializing Egg Market Orchestrator...")
            
            self.current_market_state = await self._analyze_market_state(market_data)
            self.is_initialized = True
            
            print("✅ Orchestrator initialized successfully!")
            
        except Exception as e:
            print(f"❌ Error initializing orchestrator: {str(e)}")
            raise
    
    async def _analyze_market_state(self, market_data: Dict) -> Dict:
        """Analyze current market state"""
        market_state = {
            "timestamp": datetime.now().isoformat(),
            "price_trend": "stable",
            "production_efficiency": "normal",
            "feed_cost_pressure": "moderate",
            "demand_outlook": "positive",
            "supply_balance": "adequate",
            "risk_factors": [],
            "opportunities": []
        }
        
        # Analyze price trends
        if "farm_prices" in market_data and "egg_prices" in market_data["farm_prices"]:
            egg_prices = market_data["farm_prices"]["egg_prices"]
            for geography in egg_prices:
                prices = egg_prices[geography]["prices"]
                if len(prices) >= 3:
                    recent_trend = np.mean(prices[-3:]) - np.mean(prices[-6:-3])
                    if recent_trend > 0.05:
                        market_state["price_trend"] = "increasing"
                    elif recent_trend < -0.05:
                        market_state["price_trend"] = "decreasing"
        
        # Analyze feed cost pressure
        if "farm_prices" in market_data and "feed_prices" in market_data["farm_prices"]:
            feed_prices = market_data["farm_prices"]["feed_prices"]
            for geography in feed_prices:
                if "Corn for grain" in feed_prices[geography]:
                    corn_prices = feed_prices[geography]["Corn for grain"]["prices"]
                    if len(corn_prices) >= 3:
                        recent_corn = np.mean(corn_prices[-3:])
                        if recent_corn > 300:  # High corn prices
                            market_state["feed_cost_pressure"] = "high"
                            market_state["risk_factors"].append("High feed costs")
        
        # Analyze production efficiency
        if "egg_production" in market_data:
            production_data = market_data["egg_production"]["production"]
            if "Production of eggs in shell  3  (x 1,000)" in production_data:
                for geography in production_data["Production of eggs in shell  3  (x 1,000)"]:
                    production_values = production_data["Production of eggs in shell  3  (x 1,000)"][geography]["values"]
                    if len(production_values) >= 3:
                        recent_production = np.mean(production_values[-3:])
                        if recent_production > 20000:  # High production
                            market_state["production_efficiency"] = "high"
                            market_state["opportunities"].append("High production capacity")
        
        return market_state
    
    async def run_autonomous_cycle(self) -> Dict:
        """Run one cycle of autonomous decision making"""
        if not self.is_initialized:
            return {"error": "Orchestrator not initialized"}
        
        try:
            print("🔄 Running autonomous decision cycle...")
            
            # Analyze current conditions
            current_analysis = await self._analyze_current_conditions()
            
            # Generate decisions
            decisions = await self._generate_decisions(current_analysis)
            
            # Execute decisions
            execution_results = await self._execute_decisions(decisions)
            
            # Update performance metrics
            await self._update_performance_metrics(execution_results)
            
            # Store decisions
            self.decisions_history.extend(decisions)
            
            return {
                "cycle_id": f"cycle_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                "decisions": [self._decision_to_dict(d) for d in decisions],
                "execution_results": execution_results,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {"error": str(e)}
    
    async def _analyze_current_conditions(self) -> Dict:
        """Analyze current market conditions"""
        analysis = {
            "price_volatility": "low",
            "production_capacity_utilization": 0.85,
            "feed_cost_ratio": 0.15,
            "demand_supply_ratio": 1.02,
            "seasonal_factor": 1.0,
            "risk_score": 0.3
        }
        
        # Calculate risk score based on various factors
        risk_factors = 0
        
        if self.current_market_state.get("price_trend") == "decreasing":
            risk_factors += 0.3
        
        if self.current_market_state.get("feed_cost_pressure") == "high":
            risk_factors += 0.4
        
        if len(self.current_market_state.get("risk_factors", [])) > 2:
            risk_factors += 0.3
        
        analysis["risk_score"] = min(risk_factors, 1.0)
        
        return analysis
    
    async def _generate_decisions(self, analysis: Dict) -> List[AgentDecision]:
        """Generate autonomous decisions based on analysis"""
        decisions = []
        
        # Decision 1: Production adjustment based on demand-supply ratio
        if analysis["demand_supply_ratio"] > 1.1:  # High demand
            decision = AgentDecision(
                id=f"prod_adj_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                action_type=ActionType.INCREASE_PRODUCTION,
                description="Increase production by 8% to meet rising demand",
                confidence=0.85,
                expected_impact="+12% revenue, +5% market share",
                implementation_time="2-3 weeks",
                risk_level="low",
                reasoning="Demand-supply ratio indicates undersupply. Increasing production will capture additional market share.",
                timestamp=datetime.now()
            )
            decisions.append(decision)
        
        elif analysis["demand_supply_ratio"] < 0.95:  # Low demand
            decision = AgentDecision(
                id=f"prod_reduce_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                action_type=ActionType.DECREASE_PRODUCTION,
                description="Reduce production by 5% to avoid oversupply",
                confidence=0.80,
                expected_impact="+3% margin, -2% revenue",
                implementation_time="1-2 weeks",
                risk_level="medium",
                reasoning="Demand-supply ratio indicates oversupply. Reducing production will maintain price stability.",
                timestamp=datetime.now()
            )
            decisions.append(decision)
        
        # Decision 2: Pricing strategy based on price volatility
        if analysis["price_volatility"] == "high":
            decision = AgentDecision(
                id=f"price_stabilize_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                action_type=ActionType.ADJUST_PRICING,
                description="Implement dynamic pricing to stabilize market",
                confidence=0.75,
                expected_impact="+8% margin stability, -2% volatility",
                implementation_time="1 week",
                risk_level="medium",
                reasoning="High price volatility requires dynamic pricing strategy to maintain profitability.",
                timestamp=datetime.now()
            )
            decisions.append(decision)
        
        # Decision 3: Feed optimization based on cost pressure
        if analysis["feed_cost_ratio"] > 0.20:  # High feed costs
            decision = AgentDecision(
                id=f"feed_optimize_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                action_type=ActionType.OPTIMIZE_FEED,
                description="Optimize feed mix to reduce costs by 12%",
                confidence=0.90,
                expected_impact="+6% margin, -12% feed costs",
                implementation_time="3-4 weeks",
                risk_level="low",
                reasoning="High feed costs require optimization of feed composition and sourcing.",
                timestamp=datetime.now()
            )
            decisions.append(decision)
        
        # Decision 4: Risk hedging based on risk score
        if analysis["risk_score"] > 0.6:  # High risk
            decision = AgentDecision(
                id=f"risk_hedge_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                action_type=ActionType.HEDGE_RISK,
                description="Implement hedging strategy for feed costs and prices",
                confidence=0.70,
                expected_impact="+15% risk reduction, -2% opportunity cost",
                implementation_time="2 weeks",
                risk_level="low",
                reasoning="High risk score indicates need for hedging to protect against market volatility.",
                timestamp=datetime.now()
            )
            decisions.append(decision)
        
        # Decision 5: Trade optimization
        if analysis["seasonal_factor"] > 1.1:  # Peak season
            decision = AgentDecision(
                id=f"trade_optimize_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                action_type=ActionType.TRADE_OPTIMIZATION,
                description="Optimize interprovincial trade flows for peak season",
                confidence=0.80,
                expected_impact="+10% efficiency, +5% revenue",
                implementation_time="1 week",
                risk_level="low",
                reasoning="Peak season requires optimized trade flows to maximize market coverage.",
                timestamp=datetime.now()
            )
            decisions.append(decision)
        
        return decisions
    
    async def _execute_decisions(self, decisions: List[AgentDecision]) -> Dict:
        """Execute the generated decisions"""
        execution_results = {
            "total_decisions": len(decisions),
            "executed": 0,
            "failed": 0,
            "results": []
        }
        
        for decision in decisions:
            try:
                # Simulate decision execution
                result = await self._simulate_decision_execution(decision)
                execution_results["executed"] += 1
                execution_results["results"].append({
                    "decision_id": decision.id,
                    "status": "executed",
                    "result": result
                })
            except Exception as e:
                execution_results["failed"] += 1
                execution_results["results"].append({
                    "decision_id": decision.id,
                    "status": "failed",
                    "error": str(e)
                })
        
        return execution_results
    
    async def _simulate_decision_execution(self, decision: AgentDecision) -> Dict:
        """Simulate the execution of a decision"""
        # This is a simplified simulation - in practice, this would interface with real systems
        
        execution_result = {
            "decision_id": decision.id,
            "action_type": decision.action_type.value,
            "execution_time": datetime.now().isoformat(),
            "simulated_impact": {
                "revenue_change": np.random.uniform(0.02, 0.15),
                "cost_change": np.random.uniform(-0.10, 0.05),
                "efficiency_change": np.random.uniform(0.01, 0.08)
            },
            "status": "completed"
        }
        
        return execution_result
    
    async def _update_performance_metrics(self, execution_results: Dict):
        """Update performance metrics based on execution results"""
        if "performance_metrics" not in self.performance_metrics:
            self.performance_metrics["performance_metrics"] = {
                "total_decisions": 0,
                "success_rate": 0.0,
                "avg_confidence": 0.0,
                "total_impact": 0.0
            }
        
        metrics = self.performance_metrics["performance_metrics"]
        metrics["total_decisions"] += execution_results["total_decisions"]
        metrics["success_rate"] = execution_results["executed"] / execution_results["total_decisions"]
        
        # Calculate average confidence from recent decisions
        recent_decisions = self.decisions_history[-execution_results["total_decisions"]:]
        if recent_decisions:
            metrics["avg_confidence"] = np.mean([d.confidence for d in recent_decisions])
    
    async def get_current_decisions(self) -> Dict:
        """Get current autonomous decisions"""
        recent_decisions = self.decisions_history[-10:]  # Last 10 decisions
        
        return {
            "current_decisions": [self._decision_to_dict(d) for d in recent_decisions],
            "performance_metrics": self.performance_metrics,
            "market_state": self.current_market_state,
            "timestamp": datetime.now().isoformat()
        }
    
    def _decision_to_dict(self, decision: AgentDecision) -> Dict:
        """Convert AgentDecision to dictionary"""
        return {
            "id": decision.id,
            "action_type": decision.action_type.value,
            "description": decision.description,
            "confidence": decision.confidence,
            "expected_impact": decision.expected_impact,
            "implementation_time": decision.implementation_time,
            "risk_level": decision.risk_level,
            "reasoning": decision.reasoning,
            "timestamp": decision.timestamp.isoformat()
        }
    
    async def get_decision_explanation(self, decision_id: str) -> Dict:
        """Get detailed explanation for a specific decision"""
        decision = next((d for d in self.decisions_history if d.id == decision_id), None)
        
        if not decision:
            return {"error": "Decision not found"}
        
        explanation = {
            "decision": self._decision_to_dict(decision),
            "detailed_analysis": {
                "market_conditions": self.current_market_state,
                "risk_assessment": "Based on current market volatility and feed cost pressure",
                "expected_outcomes": decision.expected_impact,
                "implementation_plan": f"Execute {decision.action_type.value} within {decision.implementation_time}",
                "monitoring_metrics": ["Revenue impact", "Cost reduction", "Market share change"]
            },
            "alternative_options": [
                "Maintain current strategy",
                "Implement gradual changes",
                "Wait for market conditions to improve"
            ],
            "success_criteria": [
                f"Confidence level > {decision.confidence}",
                "Implementation within timeline",
                "Positive impact on key metrics"
            ]
        }
        
        return explanation
