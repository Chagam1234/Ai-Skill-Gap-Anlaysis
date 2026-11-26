"""Core analyzer for processing startup ideas"""
import json
from typing import Dict, Any, Optional
from datetime import datetime
from src.models.schemas import (
    StartupIdea, 
    FeasibilityScores,
    MarketGapAnalysis,
    CompetitorAnalysis,
    RiskAssessment,
    InvestorReport,
    ValidationResult
)


class IdeaAnalyzer:
    """Analyzes startup ideas and extracts key information"""
    
    def __init__(self):
        self.idea_data: Optional[StartupIdea] = None
    
    def parse_idea(self, idea_input: Dict[str, Any]) -> StartupIdea:
        """Parse and validate startup idea input"""
        try:
            self.idea_data = StartupIdea(**idea_input)
            return self.idea_data
        except Exception as e:
            raise ValueError(f"Invalid idea format: {str(e)}")
    
    def extract_key_factors(self) -> Dict[str, Any]:
        """Extract key factors from the idea"""
        if not self.idea_data:
            raise ValueError("No idea parsed yet")
        
        return {
            "name": self.idea_data.name,
            "target_market": self.idea_data.target_market,
            "problem": self.idea_data.problem_statement,
            "solution": self.idea_data.solution,
            "revenue_model": self.idea_data.revenue_model,
            "customers": self.idea_data.target_customers,
            "team_experience": self.idea_data.team_experience
        }


class FeasibilityAnalyzer:
    """Analyzes feasibility across multiple dimensions"""
    
    def __init__(self):
        self.scores = FeasibilityScores()
    
    def assess_technical_feasibility(self, idea: StartupIdea) -> float:
        """Assess technical feasibility (0-10)"""
        score = 5.0
        
        # Factors that increase technical feasibility
        if idea.description and len(idea.description.split()) > 20:
            score += 1.5
        
        if idea.solution and "technology" in idea.solution.lower():
            score += 1.0
        
        # Cap at 10
        return min(score, 10.0)
    
    def assess_market_feasibility(self, idea: StartupIdea) -> float:
        """Assess market feasibility (0-10)"""
        score = 5.0
        
        # Factors that increase market feasibility
        if idea.target_market:
            score += 1.0
        
        if idea.problem_statement and len(idea.problem_statement) > 30:
            score += 1.5
        
        if idea.target_customers and len(idea.target_customers) > 0:
            score += 1.5
        
        return min(score, 10.0)
    
    def assess_financial_feasibility(self, idea: StartupIdea) -> float:
        """Assess financial feasibility (0-10)"""
        score = 5.0
        
        # Factors that increase financial feasibility
        if idea.revenue_model:
            score += 2.0
        
        if idea.revenue_model and "subscription" in idea.revenue_model.lower():
            score += 1.0
        
        return min(score, 10.0)
    
    def assess_team_feasibility(self, idea: StartupIdea) -> float:
        """Assess team and resource feasibility (0-10)"""
        score = 5.0
        
        # Factors that increase team feasibility
        if idea.team_experience:
            score += 3.0
        
        return min(score, 10.0)
    
    def calculate_overall_score(self, technical: float, market: float, 
                               financial: float, team: float) -> float:
        """Calculate weighted overall score"""
        from config import FEASIBILITY_WEIGHTS
        
        weights = FEASIBILITY_WEIGHTS
        overall = (
            technical * weights["technical_feasibility"] +
            market * weights["market_feasibility"] +
            financial * weights["financial_feasibility"] +
            team * weights["team_feasibility"]
        )
        return round(overall, 2)
    
    def analyze(self, idea: StartupIdea) -> FeasibilityScores:
        """Perform complete feasibility analysis"""
        technical = self.assess_technical_feasibility(idea)
        market = self.assess_market_feasibility(idea)
        financial = self.assess_financial_feasibility(idea)
        team = self.assess_team_feasibility(idea)
        
        overall = self.calculate_overall_score(technical, market, financial, team)
        
        self.scores = FeasibilityScores(
            technical_feasibility=round(technical, 2),
            market_feasibility=round(market, 2),
            financial_feasibility=round(financial, 2),
            team_feasibility=round(team, 2),
            overall_score=overall
        )
        
        return self.scores


class MarketAnalyzer:
    """Analyzes market gaps and opportunities"""
    
    def estimate_market_size(self, idea: StartupIdea) -> float:
        """Estimate total addressable market (TAM)"""
        # Simplified estimation based on market segment
        base_market = 1_000_000  # $1M base
        
        market_multipliers = {
            "b2b saas": 5.0,
            "b2c": 2.0,
            "enterprise": 8.0,
            "consumer": 1.5,
            "healthcare": 6.0,
            "fintech": 7.0,
            "edutech": 3.0
        }
        
        market_key = idea.target_market.lower()
        multiplier = 1.0
        
        for key, mult in market_multipliers.items():
            if key in market_key:
                multiplier = mult
                break
        
        return base_market * multiplier
    
    def identify_gaps(self, idea: StartupIdea) -> list:
        """Identify market gaps"""
        gaps = []
        
        if idea.problem_statement:
            gaps.append(f"Addressing: {idea.problem_statement[:50]}...")
        
        if idea.target_market:
            gaps.append(f"Untapped potential in {idea.target_market}")
        
        gaps.append("Opportunity for digital transformation")
        
        return gaps
    
    def analyze(self, idea: StartupIdea) -> MarketGapAnalysis:
        """Perform market analysis"""
        tam = self.estimate_market_size(idea)
        gaps = self.identify_gaps(idea)
        
        return MarketGapAnalysis(
            estimated_market_size=tam,
            market_growth_rate=15.5,  # Average tech market growth
            identified_gaps=gaps,
            competitor_count=5,
            differentiation_factors=[
                "Unique problem-solution fit",
                "Technology advantage",
                "Market timing"
            ]
        )
