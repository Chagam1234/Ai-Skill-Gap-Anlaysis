"""Main validation engine for startup ideas"""
from typing import Dict, Any, List
from datetime import datetime
from src.models.schemas import (
    StartupIdea, ValidationResult, RiskAssessment, InvestorReport,
    CompetitorAnalysis
)
from src.core.analyzer import IdeaAnalyzer, FeasibilityAnalyzer, MarketAnalyzer
from config import SCORE_THRESHOLDS


class RiskAnalyzer:
    """Analyzes risks associated with startup ideas"""
    
    def assess_risks(self, idea: StartupIdea, feasibility_scores: Dict) -> List[RiskAssessment]:
        """Identify and assess risks"""
        risks = []
        
        # Market risk
        if feasibility_scores.get("market_feasibility", 0) < 5:
            risks.append(RiskAssessment(
                risk_category="Market Risk",
                severity="high",
                description="Market feasibility score is low. May indicate weak market demand.",
                mitigation_strategy="Conduct deeper market research and customer validation"
            ))
        
        # Technical risk
        if feasibility_scores.get("technical_feasibility", 0) < 4:
            risks.append(RiskAssessment(
                risk_category="Technical Risk",
                severity="high",
                description="Technical implementation complexity may be underestimated.",
                mitigation_strategy="Invest in technical proof of concept and prototyping"
            ))
        
        # Team risk
        if feasibility_scores.get("team_feasibility", 0) < 4:
            risks.append(RiskAssessment(
                risk_category="Team/Execution Risk",
                severity="high",
                description="Insufficient team experience in the domain.",
                mitigation_strategy="Hire experienced advisors or key team members"
            ))
        
        # Competition risk
        risks.append(RiskAssessment(
            risk_category="Competitive Risk",
            severity="medium",
            description="Established competitors may dominate the market.",
            mitigation_strategy="Focus on differentiation and niche positioning"
        ))
        
        # Funding risk
        risks.append(RiskAssessment(
            risk_category="Funding Risk",
            severity="medium",
            description="May require significant capital investment.",
            mitigation_strategy="Develop lean MVP and secure early-stage funding"
        ))
        
        return risks


class InvestorInsightsGenerator:
    """Generates investor-ready reports"""
    
    def generate_report(self, idea: StartupIdea, feasibility_scores: Dict,
                       market_analysis: Dict, risks: List[RiskAssessment]) -> InvestorReport:
        """Generate comprehensive investor report"""
        
        overall_score = feasibility_scores.get("overall_score", 0)
        
        # Determine recommendation
        go_nogo = self._get_recommendation(overall_score)
        confidence = min(overall_score / 10.0, 1.0)
        
        report = InvestorReport(
            executive_summary=self._generate_summary(idea, overall_score),
            key_metrics={
                "feasibility_score": overall_score,
                "market_size": market_analysis.get("estimated_market_size", 0),
                "growth_potential": market_analysis.get("market_growth_rate", 0),
                "competitive_intensity": market_analysis.get("competitor_count", 0)
            },
            market_opportunity=self._analyze_market_opportunity(idea, market_analysis),
            competitive_advantage=self._identify_competitive_advantage(idea),
            risks_and_mitigation=risks,
            go_nogo_recommendation=go_nogo,
            confidence_score=round(confidence, 2)
        )
        
        return report
    
    def _generate_summary(self, idea: StartupIdea, score: float) -> str:
        """Generate executive summary"""
        potential = "high" if score >= 8 else "moderate" if score >= 6 else "low"
        return (
            f"{idea.name} is a {idea.target_market} idea with {potential} potential. "
            f"Overall feasibility score: {score}/10. "
            f"The startup addresses {idea.problem_statement or 'market needs'} "
            f"and targets {idea.target_market or 'multiple markets'}."
        )
    
    def _analyze_market_opportunity(self, idea: StartupIdea, market_analysis: Dict) -> str:
        """Analyze market opportunity"""
        tam = market_analysis.get("estimated_market_size", 0)
        return (
            f"The {idea.target_market} market presents significant opportunity with an estimated "
            f"TAM of ${tam:,.0f}. Growth rate of {market_analysis.get('market_growth_rate', 15.5)}% annually "
            f"indicates strong market dynamics. Identified gaps provide clear entry points."
        )
    
    def _identify_competitive_advantage(self, idea: StartupIdea) -> str:
        """Identify competitive advantages"""
        advantages = [
            "Unique problem-solution fit",
            "Technology differentiation",
            "Market timing advantage"
        ]
        return "Key competitive advantages: " + ", ".join(advantages)
    
    def _get_recommendation(self, score: float) -> str:
        """Generate go/no-go recommendation"""
        for category, (min_score, max_score) in SCORE_THRESHOLDS.items():
            if min_score <= score <= max_score:
                if category == "high_potential":
                    return "GO - High potential. Proceed with validation and MVP development."
                elif category == "moderate_potential":
                    return "PROCEED WITH CAUTION - Moderate potential. Focus on validation."
                elif category == "low_potential":
                    return "PIVOT/IMPROVE - Low potential. Rethink approach or pivot."
                else:
                    return "NO-GO - Not viable. Consider different idea."
        
        return "NO-GO - Unable to validate"


class StartupValidator:
    """Main validation engine orchestrating all analysis"""
    
    def __init__(self):
        self.idea_analyzer = IdeaAnalyzer()
        self.feasibility_analyzer = FeasibilityAnalyzer()
        self.market_analyzer = MarketAnalyzer()
        self.risk_analyzer = RiskAnalyzer()
        self.insights_generator = InvestorInsightsGenerator()
        self.validation_result: Dict[str, Any] = {}
    
    def validate_idea(self, idea_input: Dict[str, Any]) -> 'ValidationResult':
        """Main validation pipeline"""
        
        # Step 1: Parse idea
        idea = self.idea_analyzer.parse_idea(idea_input)
        
        # Step 2: Feasibility analysis
        feasibility_scores = self.feasibility_analyzer.analyze(idea)
        feasibility_dict = feasibility_scores.dict()
        
        # Step 3: Market analysis
        market_analysis = self.market_analyzer.analyze(idea)
        market_dict = market_analysis.dict()
        
        # Step 4: Risk assessment
        risks = self.risk_analyzer.assess_risks(idea, feasibility_dict)
        
        # Step 5: Investor report generation
        investor_report = self.insights_generator.generate_report(
            idea, feasibility_dict, market_dict, risks
        )
        
        # Step 6: Compile results
        result = ValidationResult(
            idea=idea,
            feasibility_scores=feasibility_scores,
            market_analysis=market_analysis,
            competitor_analysis=self._get_competitor_analysis(),
            risk_assessment=risks,
            investor_report=investor_report,
            generated_at=datetime.now().isoformat(),
            recommendation=investor_report.go_nogo_recommendation
        )
        
        self.validation_result = result.dict()
        return result
    
    def _get_competitor_analysis(self) -> List[CompetitorAnalysis]:
        """Get competitor analysis (simplified)"""
        competitors = [
            CompetitorAnalysis(
                name="Competitor 1",
                strengths=["Market presence", "Funding"],
                weaknesses=["Limited innovation"],
                market_share=35.0
            ),
            CompetitorAnalysis(
                name="Competitor 2",
                strengths=["Technology"],
                weaknesses=["Customer service"],
                market_share=25.0
            )
        ]
        return competitors
    
    def get_report(self) -> Dict[str, Any]:
        """Get the validation report"""
        if not self.validation_result:
            raise ValueError("No validation performed yet")
        
        return self.validation_result
    
    def export_report(self, format: str = "json") -> str:
        """Export report in specified format"""
        import json
        
        if format == "json":
            return json.dumps(self.validation_result, indent=2, default=str)
        else:
            return str(self.validation_result)
