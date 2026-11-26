"""Data sources for market and competitor analysis"""
from typing import Dict, List, Any
import json


class MarketDataSource:
    """Access market research data"""
    
    MARKET_DATA = {
        "B2B SaaS": {
            "base_market_size": 500_000_000,
            "growth_rate": 18.5,
            "saturation": 40
        },
        "B2C": {
            "base_market_size": 200_000_000,
            "growth_rate": 12.0,
            "saturation": 60
        },
        "Healthcare": {
            "base_market_size": 800_000_000,
            "growth_rate": 15.0,
            "saturation": 35
        },
        "FinTech": {
            "base_market_size": 600_000_000,
            "growth_rate": 22.0,
            "saturation": 45
        }
    }
    
    @classmethod
    def get_market_data(cls, market_segment: str) -> Dict[str, float]:
        """Get market data for a segment"""
        return cls.MARKET_DATA.get(market_segment, cls.MARKET_DATA["B2B SaaS"])


class CompetitorDataSource:
    """Access competitor information"""
    
    COMPETITORS = {
        "B2B SaaS": [
            {
                "name": "Salesforce",
                "market_share": 25,
                "strengths": ["Brand recognition", "Large ecosystem"],
                "weaknesses": ["High cost", "Complex onboarding"]
            },
            {
                "name": "HubSpot",
                "market_share": 15,
                "strengths": ["User-friendly", "Good integration"],
                "weaknesses": ["Limited customization", "Growing competition"]
            }
        ],
        "Healthcare": [
            {
                "name": "Epic",
                "market_share": 30,
                "strengths": ["Hospital integration", "Established"],
                "weaknesses": ["Expensive", "Outdated UI"]
            }
        ]
    }
    
    @classmethod
    def get_competitors(cls, market_segment: str) -> List[Dict[str, Any]]:
        """Get competitors for market segment"""
        return cls.COMPETITORS.get(market_segment, [])


class TrendAnalyzer:
    """Analyze market trends"""
    
    TRENDS = {
        "AI/ML": 9.2,
        "Blockchain": 6.5,
        "Cloud": 8.8,
        "IoT": 7.3,
        "Cybersecurity": 8.9,
        "Healthcare Tech": 8.4,
        "FinTech": 8.7
    }
    
    @classmethod
    def get_trend_score(cls, keyword: str) -> float:
        """Get trend score for keyword (0-10)"""
        for key, score in cls.TRENDS.items():
            if key.lower() in keyword.lower():
                return score
        return 5.0


class FeasibilityDatabase:
    """Database of feasibility benchmarks"""
    
    BENCHMARKS = {
        "technical_complexity": {
            "low": 8.0,
            "medium": 5.0,
            "high": 2.0
        },
        "market_size": {
            "small": 2.0,
            "medium": 5.0,
            "large": 8.0
        },
        "competition_level": {
            "low": 8.0,
            "medium": 5.0,
            "high": 2.0
        }
    }
    
    @classmethod
    def get_benchmark(cls, category: str, level: str) -> float:
        """Get benchmark score"""
        return cls.BENCHMARKS.get(category, {}).get(level, 5.0)
