"""Example usage of startup validator"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.core.validator import StartupValidator
from src.utils.helpers import ReportFormatter, MetricsCalculator


def example_validation():
    """Run example validation"""
    
    # Example startup idea
    startup_idea = {
        "name": "CloudSync Pro",
        "description": "AI-powered data synchronization platform that automatically optimizes and manages data across multiple cloud services",
        "target_market": "B2B SaaS",
        "problem_statement": "Organizations struggle with data fragmentation across multiple cloud providers, leading to inefficiencies and data inconsistency",
        "solution": "Machine learning algorithms that intelligently sync, deduplicate, and optimize data across AWS, Azure, and Google Cloud",
        "revenue_model": "Freemium model with paid tiers based on data volume and advanced features",
        "target_customers": ["Enterprise IT Teams", "Cloud Architects", "DevOps Engineers", "Data Architects"],
        "team_experience": "Team includes former Google Cloud engineers and AWS architects with 15+ years combined experience"
    }
    
    print("="*80)
    print("STARTUP IDEA VALIDATION EXAMPLE")
    print("="*80)
    print(f"\nValidating: {startup_idea['name']}")
    print(f"Market: {startup_idea['target_market']}")
    print()
    
    # Run validation
    validator = StartupValidator()
    result = validator.validate_idea(startup_idea)
    
    # Extract key data
    result_dict = result.dict()
    scores = result_dict['feasibility_scores']
    market = result_dict['market_analysis']
    
    # Print feasibility scores
    print("📊 FEASIBILITY ANALYSIS")
    print("-" * 40)
    print(f"Technical Feasibility:  {scores['technical_feasibility']:.1f}/10")
    print(f"Market Feasibility:     {scores['market_feasibility']:.1f}/10")
    print(f"Financial Feasibility:  {scores['financial_feasibility']:.1f}/10")
    print(f"Team Feasibility:       {scores['team_feasibility']:.1f}/10")
    print(f"{'='*40}")
    print(f"OVERALL SCORE:          {scores['overall_score']:.1f}/10")
    print()
    
    # Print market analysis
    print("🎯 MARKET ANALYSIS")
    print("-" * 40)
    print(f"Estimated TAM:  ${market['estimated_market_size']:,.0f}")
    print(f"Growth Rate:    {market['market_growth_rate']:.1f}% annually")
    print(f"Competition:    {market['competitor_count']} main competitors")
    print()
    
    # Calculate advanced metrics
    calculator = MetricsCalculator()
    success_prob = calculator.calculate_success_probability(scores['overall_score'])
    roi = calculator.calculate_roi_potential(market['estimated_market_size'], scores['overall_score'])
    
    print("💰 INVESTMENT POTENTIAL")
    print("-" * 40)
    print(f"Success Probability:    {success_prob:.0%}")
    print(f"Estimated ROI:          {roi['base_roi_percentage']:.1f}%")
    print(f"Market-Adjusted ROI:    {roi['market_adjusted_roi']:.1f}%")
    print(f"Investment Horizon:     {roi['investment_horizon_years']} years")
    print()
    
    # Print recommendation
    print("✅ RECOMMENDATION")
    print("-" * 40)
    recommendation = result_dict['recommendation']
    print(recommendation)
    print()
    
    # Show how to export
    print("📄 EXPORT OPTIONS")
    print("-" * 40)
    print("Export to JSON:")
    json_report = ReportFormatter.to_json(result_dict)
    print(json_report[:200] + "...\n")
    
    print("Export to Markdown:")
    md_report = ReportFormatter.to_markdown(result_dict)
    print(md_report[:300] + "...\n")
    
    print("="*80)


if __name__ == "__main__":
    example_validation()
