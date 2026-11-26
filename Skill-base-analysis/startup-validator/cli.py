"""Interactive CLI tool for startup validation"""
import argparse
import json
import sys
from pathlib import Path
from typing import Dict, Any

sys.path.insert(0, str(Path(__file__).parent))

from src.core.validator import StartupValidator
from src.utils.helpers import ReportFormatter
from src.analysis.advanced import ROICalculator


class StartupValidatorCLI:
    """Command-line interface for startup validation"""
    
    def __init__(self):
        self.validator = StartupValidator()
    
    def validate_from_json(self, json_file: str) -> None:
        """Validate idea from JSON file"""
        try:
            with open(json_file, 'r') as f:
                idea_data = json.load(f)
            
            print(f"Loading idea from {json_file}...")
            self.run_validation(idea_data)
        
        except FileNotFoundError:
            print(f"Error: File {json_file} not found")
            sys.exit(1)
        except json.JSONDecodeError:
            print("Error: Invalid JSON format")
            sys.exit(1)
    
    def validate_from_cli(self) -> None:
        """Validate idea from CLI input"""
        print("\n🚀 STARTUP IDEA VALIDATOR")
        print("=" * 50)
        
        idea_data = {
            "name": input("Startup Name: ").strip(),
            "description": input("Description: ").strip(),
            "target_market": input("Target Market: ").strip(),
            "problem_statement": input("Problem Statement (optional): ").strip() or None,
            "solution": input("Solution (optional): ").strip() or None,
            "revenue_model": input("Revenue Model (optional): ").strip() or None,
            "team_experience": input("Team Experience (optional): ").strip() or None
        }
        
        self.run_validation(idea_data)
    
    def run_validation(self, idea_data: Dict[str, Any]) -> None:
        """Execute validation and display results"""
        try:
            print("\n⏳ Validating startup idea...")
            result = self.validator.validate_idea(idea_data)
            result_dict = result.dict()
            
            self._print_results(result_dict)
        
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            sys.exit(1)
    
    def _print_results(self, result: Dict[str, Any]) -> None:
        """Display validation results"""
        idea = result.get("idea", {})
        scores = result.get("feasibility_scores", {})
        market = result.get("market_analysis", {})
        
        print("\n" + "=" * 60)
        print(f"VALIDATION REPORT: {idea.get('name')}")
        print("=" * 60)
        
        # Scores
        print("\n📊 FEASIBILITY SCORES")
        print(f"  Technical:  {scores.get('technical_feasibility', 0):.1f}/10")
        print(f"  Market:     {scores.get('market_feasibility', 0):.1f}/10")
        print(f"  Financial:  {scores.get('financial_feasibility', 0):.1f}/10")
        print(f"  Team:       {scores.get('team_feasibility', 0):.1f}/10")
        print(f"  {'─' * 40}")
        print(f"  OVERALL:    {scores.get('overall_score', 0):.1f}/10")
        
        # Market
        print("\n🎯 MARKET ANALYSIS")
        print(f"  TAM:           ${market.get('estimated_market_size', 0):,.0f}")
        print(f"  Growth Rate:   {market.get('market_growth_rate', 0):.1f}%")
        print(f"  Competitors:   {market.get('competitor_count', 0)}")
        
        # Recommendation
        print("\n✅ RECOMMENDATION")
        print(f"  {result.get('recommendation')}")
        print("\n" + "=" * 60)


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="Startup Idea Validation System"
    )
    
    parser.add_argument(
        '--file', '-f',
        help='Load idea from JSON file',
        type=str
    )
    
    parser.add_argument(
        '--format', '-fmt',
        choices=['json', 'markdown', 'html'],
        default='json',
        help='Output format'
    )
    
    parser.add_argument(
        '--quick', '-q',
        action='store_true',
        help='Quick validation (scores only)'
    )
    
    args = parser.parse_args()
    
    cli = StartupValidatorCLI()
    
    if args.file:
        cli.validate_from_json(args.file)
    else:
        cli.validate_from_cli()


if __name__ == "__main__":
    main()
