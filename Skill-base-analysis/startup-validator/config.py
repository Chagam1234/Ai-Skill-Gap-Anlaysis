"""Configuration for Startup Validator System"""
import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = "gpt-4"

# System Configuration
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# Analysis Parameters
FEASIBILITY_WEIGHTS = {
    "technical_feasibility": 0.25,
    "market_feasibility": 0.30,
    "financial_feasibility": 0.25,
    "team_feasibility": 0.20
}

MARKET_ANALYSIS_DEPTH = 5  # Number of competitors to analyze
MIN_MARKET_SIZE_THRESHOLD = 100_000  # Minimum market size in USD

# Scoring Thresholds
SCORE_THRESHOLDS = {
    "high_potential": (8.0, 10.0),
    "moderate_potential": (6.0, 7.9),
    "low_potential": (4.0, 5.9),
    "not_viable": (0.0, 3.9)
}

# Data Sources Configuration
DATA_SOURCES = {
    "market_research": True,
    "competitor_api": True,
    "trend_analysis": True,
    "financial_data": True
}
