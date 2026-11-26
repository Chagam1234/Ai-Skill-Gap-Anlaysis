"""Data models and schemas for startup validation"""
from typing import Optional, Dict, List, Any
from pydantic import BaseModel, Field


class StartupIdea(BaseModel):
    """Schema for startup idea input"""
    name: str = Field(..., description="Name of the startup")
    description: str = Field(..., description="Detailed description of the idea")
    target_market: str = Field(..., description="Target market segment")
    problem_statement: Optional[str] = Field(None, description="Problem being solved")
    solution: Optional[str] = Field(None, description="Proposed solution")
    revenue_model: Optional[str] = Field(None, description="How the startup will make money")
    target_customers: Optional[List[str]] = Field(None, description="Key customer segments")
    team_experience: Optional[str] = Field(None, description="Relevant team experience")


class FeasibilityScores(BaseModel):
    """Feasibility assessment across dimensions"""
    technical_feasibility: float = Field(0.0, ge=0.0, le=10.0)
    market_feasibility: float = Field(0.0, ge=0.0, le=10.0)
    financial_feasibility: float = Field(0.0, ge=0.0, le=10.0)
    team_feasibility: float = Field(0.0, ge=0.0, le=10.0)
    overall_score: float = Field(0.0, ge=0.0, le=10.0)


class MarketGapAnalysis(BaseModel):
    """Market gap analysis results"""
    estimated_market_size: float = Field(description="Estimated total addressable market")
    market_growth_rate: float = Field(description="Expected annual growth rate")
    identified_gaps: List[str] = Field(default=[], description="Identified market gaps")
    competitor_count: int = Field(description="Number of competitors")
    differentiation_factors: List[str] = Field(default=[], description="Unique selling points")


class CompetitorAnalysis(BaseModel):
    """Competitor information"""
    name: str
    strengths: List[str]
    weaknesses: List[str]
    market_share: Optional[float] = None


class RiskAssessment(BaseModel):
    """Risk analysis"""
    risk_category: str
    severity: str = Field("medium", description="low | medium | high")
    description: str
    mitigation_strategy: str


class InvestorReport(BaseModel):
    """Investor-ready report"""
    executive_summary: str
    key_metrics: Dict[str, Any]
    market_opportunity: str
    competitive_advantage: str
    risks_and_mitigation: List[RiskAssessment]
    go_nogo_recommendation: str
    confidence_score: float


class ValidationResult(BaseModel):
    """Complete validation result"""
    idea: StartupIdea
    feasibility_scores: FeasibilityScores
    market_analysis: MarketGapAnalysis
    competitor_analysis: List[CompetitorAnalysis]
    risk_assessment: List[RiskAssessment]
    investor_report: InvestorReport
    generated_at: str
    recommendation: str
