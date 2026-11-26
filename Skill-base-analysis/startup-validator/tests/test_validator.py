"""Unit tests for startup validator"""
import unittest
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core.validator import StartupValidator, FeasibilityAnalyzer, MarketAnalyzer
from src.models.schemas import StartupIdea


class TestFeasibilityAnalyzer(unittest.TestCase):
    """Test feasibility analysis"""
    
    def setUp(self):
        self.analyzer = FeasibilityAnalyzer()
    
    def test_technical_feasibility_scoring(self):
        """Test technical feasibility calculation"""
        idea = StartupIdea(
            name="Test",
            description="A detailed description with multiple words to test scoring",
            target_market="B2B SaaS",
            solution="Technology-based solution"
        )
        score = self.analyzer.assess_technical_feasibility(idea)
        self.assertGreater(score, 0)
        self.assertLessEqual(score, 10)
    
    def test_overall_score_calculation(self):
        """Test overall score calculation"""
        overall = self.analyzer.calculate_overall_score(8.0, 7.5, 6.5, 8.5)
        self.assertGreater(overall, 0)
        self.assertLessEqual(overall, 10)


class TestMarketAnalyzer(unittest.TestCase):
    """Test market analysis"""
    
    def setUp(self):
        self.analyzer = MarketAnalyzer()
    
    def test_market_size_estimation(self):
        """Test market size estimation"""
        idea = StartupIdea(
            name="Test",
            description="Test idea",
            target_market="B2B SaaS"
        )
        size = self.analyzer.estimate_market_size(idea)
        self.assertGreater(size, 0)


class TestStartupValidator(unittest.TestCase):
    """Test main validator"""
    
    def setUp(self):
        self.validator = StartupValidator()
    
    def test_validate_idea_complete(self):
        """Test complete idea validation"""
        idea_data = {
            "name": "TestStartup",
            "description": "Test startup idea for validation",
            "target_market": "B2B SaaS",
            "problem_statement": "Solving a real problem",
            "solution": "Technology-driven solution",
            "revenue_model": "Subscription-based"
        }
        
        result = self.validator.validate_idea(idea_data)
        
        # Check all components are present
        self.assertIsNotNone(result.feasibility_scores)
        self.assertIsNotNone(result.market_analysis)
        self.assertIsNotNone(result.investor_report)
        self.assertGreater(result.feasibility_scores.overall_score, 0)


if __name__ == '__main__':
    unittest.main()
