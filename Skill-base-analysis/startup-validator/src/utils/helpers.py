"""Utility functions for startup validation"""
import json
from datetime import datetime
from typing import Dict, Any, List


class ReportFormatter:
    """Format and export validation reports"""
    
    @staticmethod
    def to_json(data: Dict[str, Any]) -> str:
        """Convert to JSON format"""
        return json.dumps(data, indent=2, default=str)
    
    @staticmethod
    def to_markdown(result: Dict[str, Any]) -> str:
        """Convert to Markdown format"""
        idea = result.get("idea", {})
        scores = result.get("feasibility_scores", {})
        market = result.get("market_analysis", {})
        recommendation = result.get("recommendation", "N/A")
        
        md = f"""# Startup Validation Report

## {idea.get('name')}

### Executive Summary
- **Target Market**: {idea.get('target_market')}
- **Description**: {idea.get('description')}
- **Problem**: {idea.get('problem_statement', 'N/A')}

### Feasibility Scores

| Dimension | Score |
|-----------|-------|
| Technical Feasibility | {scores.get('technical_feasibility', 0)}/10 |
| Market Feasibility | {scores.get('market_feasibility', 0)}/10 |
| Financial Feasibility | {scores.get('financial_feasibility', 0)}/10 |
| Team Feasibility | {scores.get('team_feasibility', 0)}/10 |
| **OVERALL** | **{scores.get('overall_score', 0)}/10** |

### Market Analysis

- **Estimated TAM**: ${market.get('estimated_market_size', 0):,.0f}
- **Growth Rate**: {market.get('market_growth_rate', 0)}%
- **Identified Gaps**: {len(market.get('identified_gaps', []))}
- **Competitor Count**: {market.get('competitor_count', 0)}

### Recommendation

**{recommendation}**

---
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        return md
    
    @staticmethod
    def to_html(result: Dict[str, Any]) -> str:
        """Convert to HTML format"""
        idea = result.get("idea", {})
        scores = result.get("feasibility_scores", {})
        overall_score = scores.get('overall_score', 0)
        
        # Color coding based on score
        if overall_score >= 8:
            color = "green"
            status = "HIGH POTENTIAL"
        elif overall_score >= 6:
            color = "orange"
            status = "MODERATE POTENTIAL"
        else:
            color = "red"
            status = "LOW POTENTIAL"
        
        html = f"""<!DOCTYPE html>
<html>
<head>
    <title>Startup Validation Report</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        .header {{ color: {color}; font-size: 24px; font-weight: bold; }}
        .score {{ font-size: 48px; color: {color}; font-weight: bold; }}
        .status {{ color: {color}; font-size: 18px; }}
        table {{ border-collapse: collapse; width: 100%; margin: 20px 0; }}
        th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
        th {{ background-color: #f2f2f2; }}
    </style>
</head>
<body>
    <div class="header">{idea.get('name')}</div>
    <p><strong>Target Market:</strong> {idea.get('target_market')}</p>
    
    <div class="score">{overall_score}/10</div>
    <div class="status">{status}</div>
    
    <h2>Feasibility Scores</h2>
    <table>
        <tr>
            <th>Dimension</th>
            <th>Score</th>
        </tr>
        <tr>
            <td>Technical</td>
            <td>{scores.get('technical_feasibility', 0)}</td>
        </tr>
        <tr>
            <td>Market</td>
            <td>{scores.get('market_feasibility', 0)}</td>
        </tr>
        <tr>
            <td>Financial</td>
            <td>{scores.get('financial_feasibility', 0)}</td>
        </tr>
        <tr>
            <td>Team</td>
            <td>{scores.get('team_feasibility', 0)}</td>
        </tr>
    </table>
</body>
</html>"""
        return html


class MetricsCalculator:
    """Calculate advanced metrics for analysis"""
    
    @staticmethod
    def calculate_market_saturation(competitor_count: int) -> float:
        """Calculate market saturation percentage"""
        # Simplified model
        return min(100.0, (competitor_count * 15.0))
    
    @staticmethod
    def calculate_success_probability(overall_score: float) -> float:
        """Estimate probability of success"""
        # Based on historical data
        if overall_score >= 8:
            return 0.75
        elif overall_score >= 6:
            return 0.45
        elif overall_score >= 4:
            return 0.20
        else:
            return 0.05
    
    @staticmethod
    def calculate_roi_potential(market_size: float, overall_score: float) -> Dict[str, float]:
        """Estimate ROI potential"""
        base_roi = (overall_score / 10.0) * 100
        market_multiplier = min(market_size / 1_000_000, 5.0)
        
        return {
            "base_roi_percentage": round(base_roi, 2),
            "market_adjusted_roi": round(base_roi * market_multiplier, 2),
            "investment_horizon_years": 5 + int(overall_score)
        }
