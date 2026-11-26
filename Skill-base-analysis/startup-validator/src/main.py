"""Main entry point for Startup Validator System"""
import json
import sys
from pathlib import Path
from typing import Dict, Any

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core.validator import StartupValidator
from src.models.schemas import StartupIdea


def print_validation_results(result: Dict[str, Any]) -> None:
    """Pretty print validation results"""
    print("\n" + "="*80)
    print("STARTUP IDEA VALIDATION REPORT")
    print("="*80 + "\n")
    
    # Idea Summary
    print("📋 IDEA SUMMARY")
    print("-" * 40)
    idea = result.get("idea", {})
    print(f"Name: {idea.get('name', 'N/A')}")
    print(f"Target Market: {idea.get('target_market', 'N/A')}")
    print(f"Description: {idea.get('description', 'N/A')[:100]}...\n")
    
    # Feasibility Scores
    print("📊 FEASIBILITY SCORES")
    print("-" * 40)
    scores = result.get("feasibility_scores", {})
    print(f"Technical Feasibility: {scores.get('technical_feasibility', 0)}/10")
    print(f"Market Feasibility: {scores.get('market_feasibility', 0)}/10")
    print(f"Financial Feasibility: {scores.get('financial_feasibility', 0)}/10")
    print(f"Team Feasibility: {scores.get('team_feasibility', 0)}/10")
    print(f"OVERALL SCORE: {scores.get('overall_score', 0)}/10\n")
    
    # Market Analysis
    print("🎯 MARKET ANALYSIS")
    print("-" * 40)
    market = result.get("market_analysis", {})
    print(f"Estimated Market Size: ${market.get('estimated_market_size', 0):,.0f}")
    print(f"Market Growth Rate: {market.get('market_growth_rate', 0)}%")
    print(f"Identified Gaps: {len(market.get('identified_gaps', []))} opportunities")
    print(f"Competitor Count: {market.get('competitor_count', 0)}\n")
    
    # Risk Assessment
    print("⚠️  RISK ASSESSMENT")
    print("-" * 40)
    risks = result.get("risk_assessment", [])
    for risk in risks:
        print(f"• {risk.get('risk_category')} ({risk.get('severity').upper()})")
        print(f"  Description: {risk.get('description')}")
        print(f"  Mitigation: {risk.get('mitigation_strategy')}\n")
    
    # Investor Report
    print("💼 INVESTOR INSIGHTS")
    print("-" * 40)
    report = result.get("investor_report", {})
    print(f"Executive Summary:\n{report.get('executive_summary', 'N/A')}\n")
    print(f"Market Opportunity:\n{report.get('market_opportunity', 'N/A')}\n")
    print(f"Competitive Advantage:\n{report.get('competitive_advantage', 'N/A')}\n")
    
    # Recommendation
    print("✅ RECOMMENDATION")
    print("-" * 40)
    print(f"{result.get('recommendation', 'UNABLE TO DETERMINE')}")
    print(f"Confidence Score: {report.get('confidence_score', 0):.0%}\n")
    
    print("="*80 + "\n")


def get_user_input() -> Dict[str, Any]:
    """Get startup idea from user input"""
    print("\n🚀 STARTUP IDEA VALIDATOR")
    print("=" * 40)
    print("Please provide details about your startup idea:\n")
    
    idea = {}
    idea["name"] = input("Startup Name: ").strip()
    idea["description"] = input("Description (what does it do?): ").strip()
    idea["target_market"] = input("Target Market (e.g., B2B SaaS): ").strip()
    idea["problem_statement"] = input("Problem Statement (optional): ").strip() or None
    idea["solution"] = input("Your Solution (optional): ").strip() or None
    idea["revenue_model"] = input("Revenue Model (optional, e.g., subscription): ").strip() or None
    
    customers_input = input("Target Customers (comma-separated, optional): ").strip()
    idea["target_customers"] = [c.strip() for c in customers_input.split(",")] if customers_input else None
    
    idea["team_experience"] = input("Relevant Team Experience (optional): ").strip() or None
    
    return idea


def main():
    """Main function"""
    try:
        # Get user input or use example
        use_example = input("\nUse example data? (y/n): ").strip().lower() == 'y'
        
        if use_example:
            idea_data = {
                "name": "HealthTech AI",
                "description": "AI-powered platform for early disease detection using medical imaging",
                "target_market": "B2B Healthcare",
                "problem_statement": "Early disease detection is critical but often delayed due to imaging backlogs",
                "solution": "Machine learning algorithms trained on millions of medical images for instant analysis",
                "revenue_model": "SaaS subscription for hospitals, clinics, and diagnostic centers",
                "target_customers": ["Hospitals", "Diagnostic Centers", "Medical Clinics"],
                "team_experience": "Team has 10+ years in healthcare IT and ML expertise"
            }
        else:
            idea_data = get_user_input()
        
        print("\n🔄 Validating startup idea...")
        
        # Run validation
        validator = StartupValidator()
        result = validator.validate_idea(idea_data)
        
        # Print results
        print_validation_results(result.dict())
        
        # Offer to save report
        save = input("Save report to file? (y/n): ").strip().lower() == 'y'
        if save:
            filename = f"validation_report_{idea_data['name'].replace(' ', '_')}.json"
            with open(filename, 'w') as f:
                json.dump(result.dict(), f, indent=2, default=str)
            print(f"✅ Report saved to {filename}")
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
