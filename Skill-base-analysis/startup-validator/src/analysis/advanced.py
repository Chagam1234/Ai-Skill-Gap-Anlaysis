"""Advanced analysis modules for deep insights"""
from typing import Dict, List, Any
import json
from datetime import datetime, timedelta


class CompetitiveIntelligence:
    """Advanced competitive analysis"""
    
    def analyze_competitive_landscape(self, market_segment: str, 
                                     competitors: List[Dict]) -> Dict[str, Any]:
        """Analyze overall competitive landscape"""
        
        total_market_share = sum(c.get('market_share', 0) for c in competitors)
        
        return {
            "total_competitors": len(competitors),
            "market_concentration": self._calculate_hhi(competitors),
            "market_share_distribution": total_market_share,
            "opportunities": self._identify_opportunities(competitors),
            "threats": self._identify_threats(competitors)
        }
    
    def _calculate_hhi(self, competitors: List[Dict]) -> float:
        """Calculate Herfindahl-Hirschman Index"""
        total = sum((c.get('market_share', 0) ** 2) for c in competitors)
        return total
    
    def _identify_opportunities(self, competitors: List[Dict]) -> List[str]:
        """Identify market opportunities"""
        opportunities = []
        
        for competitor in competitors:
            weaknesses = competitor.get('weaknesses', [])
            for weakness in weaknesses:
                opportunities.append(f"Address competitor weakness: {weakness}")
        
        return opportunities
    
    def _identify_threats(self, competitors: List[Dict]) -> List[str]:
        """Identify market threats"""
        threats = []
        
        for competitor in competitors:
            strengths = competitor.get('strengths', [])
            for strength in strengths:
                threats.append(f"Competitor strength: {strength}")
        
        return threats


class TrendingAnalyzer:
    """Analyze technology and market trends"""
    
    TECH_TRENDS = {
        "AI/Machine Learning": {"trend_score": 9.5, "momentum": "rising"},
        "Blockchain": {"trend_score": 7.2, "momentum": "stable"},
        "IoT": {"trend_score": 7.8, "momentum": "rising"},
        "Quantum Computing": {"trend_score": 6.5, "momentum": "rising"},
        "Low-Code/No-Code": {"trend_score": 8.7, "momentum": "rising"},
        "Edge Computing": {"trend_score": 8.2, "momentum": "rising"},
        "5G": {"trend_score": 8.4, "momentum": "rising"}
    }
    
    def analyze_trend_alignment(self, keywords: List[str]) -> Dict[str, float]:
        """Analyze how well idea aligns with current trends"""
        
        alignment_scores = {}
        
        for keyword in keywords:
            best_match = None
            best_score = 0
            
            for trend, data in self.TECH_TRENDS.items():
                if keyword.lower() in trend.lower():
                    if data['trend_score'] > best_score:
                        best_score = data['trend_score']
                        best_match = trend
            
            if best_match:
                alignment_scores[best_match] = best_score
        
        return alignment_scores


class ROICalculator:
    """Calculate potential return on investment"""
    
    def calculate_investor_return(self, idea_name: str, feasibility_score: float,
                                 market_size: float, initial_investment: float = 1_000_000) -> Dict[str, Any]:
        """Calculate potential investor returns"""
        
        # Success probability based on feasibility
        if feasibility_score >= 8:
            success_probability = 0.75
            years_to_profit = 2
        elif feasibility_score >= 6:
            success_probability = 0.40
            years_to_profit = 3
        else:
            success_probability = 0.15
            years_to_profit = 4
        
        # Market penetration scenarios
        scenarios = {
            "conservative": 0.02,  # 2% market share
            "moderate": 0.05,      # 5% market share
            "optimistic": 0.10     # 10% market share
        }
        
        returns = {}
        for scenario, penetration in scenarios.items():
            revenue = market_size * penetration
            ebitda_margin = 0.30
            ebitda = revenue * ebitda_margin
            
            # Simple multiple valuation (revenue multiple)
            valuation = revenue * (8 if scenario == "optimistic" else 
                                  5 if scenario == "moderate" else 3)
            
            roi = ((valuation - initial_investment) / initial_investment) * 100
            
            returns[scenario] = {
                "projected_revenue": revenue,
                "projected_valuation": valuation,
                "roi_percentage": roi,
                "years_to_profitability": years_to_profit
            }
        
        expected_value = sum(
            returns[s]['roi_percentage'] * success_probability / len(scenarios)
            for s in scenarios
        )
        
        return {
            "initial_investment": initial_investment,
            "success_probability": success_probability,
            "scenarios": returns,
            "expected_value_roi": round(expected_value, 2)
        }


class ImpactAssessment:
    """Assess social and environmental impact"""
    
    def evaluate_impact(self, idea_description: str) -> Dict[str, Any]:
        """Evaluate potential positive and negative impacts"""
        
        positive_impacts = []
        negative_impacts = []
        
        # Simple keyword-based analysis
        positive_keywords = {
            "sustainability": "Environmental sustainability impact",
            "efficiency": "Operational efficiency gains",
            "access": "Improved access to services",
            "health": "Health and wellness benefits",
            "education": "Educational value"
        }
        
        for keyword, impact in positive_keywords.items():
            if keyword.lower() in idea_description.lower():
                positive_impacts.append(impact)
        
        return {
            "positive_impacts": positive_impacts if positive_impacts else ["Creates jobs", "Economic growth"],
            "negative_impacts": negative_impacts,
            "sustainability_score": 6.5,
            "social_benefit_score": 7.0
        }
