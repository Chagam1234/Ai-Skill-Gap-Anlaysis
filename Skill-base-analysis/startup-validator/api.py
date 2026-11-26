"""REST API for Startup Validator using Flask"""
from flask import Flask, request, jsonify
import sys
from pathlib import Path
from datetime import datetime

sys.path.insert(0, str(Path(__file__).parent))

from src.core.validator import StartupValidator
from src.utils.helpers import ReportFormatter
from src.analysis.advanced import ROICalculator, CompetitiveIntelligence

app = Flask(__name__)
validator = StartupValidator()


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "timestamp": datetime.now().isoformat()})


@app.route('/api/v1/validate', methods=['POST'])
def validate_startup():
    """Validate a startup idea"""
    try:
        idea_data = request.json
        
        if not idea_data:
            return jsonify({"error": "No idea data provided"}), 400
        
        # Validate required fields
        required_fields = ["name", "description", "target_market"]
        for field in required_fields:
            if field not in idea_data:
                return jsonify({"error": f"Missing required field: {field}"}), 400
        
        # Run validation
        result = validator.validate_idea(idea_data)
        result_dict = result.dict()
        
        return jsonify({
            "success": True,
            "data": result_dict,
            "timestamp": datetime.now().isoformat()
        }), 200
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/v1/validate/quick', methods=['POST'])
def quick_validation():
    """Quick validation returning only scores"""
    try:
        idea_data = request.json
        result = validator.validate_idea(idea_data)
        
        scores = result.feasibility_scores.dict()
        recommendation = result.recommendation
        
        return jsonify({
            "success": True,
            "scores": scores,
            "recommendation": recommendation,
            "timestamp": datetime.now().isoformat()
        }), 200
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/v1/export/<format>', methods=['POST'])
def export_report(format):
    """Export validation report in specified format"""
    try:
        idea_data = request.json
        result = validator.validate_idea(idea_data)
        result_dict = result.dict()
        
        if format == 'json':
            return jsonify(result_dict), 200
        elif format == 'markdown':
            md_report = ReportFormatter.to_markdown(result_dict)
            return md_report, 200, {"Content-Type": "text/markdown"}
        elif format == 'html':
            html_report = ReportFormatter.to_html(result_dict)
            return html_report, 200, {"Content-Type": "text/html"}
        else:
            return jsonify({"error": f"Unsupported format: {format}"}), 400
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/v1/roi-analysis', methods=['POST'])
def roi_analysis():
    """Analyze ROI potential"""
    try:
        data = request.json
        idea_name = data.get('name', 'Startup')
        feasibility_score = data.get('feasibility_score', 5.0)
        market_size = data.get('market_size', 1_000_000)
        initial_investment = data.get('initial_investment', 1_000_000)
        
        calculator = ROICalculator()
        roi_result = calculator.calculate_investor_return(
            idea_name, feasibility_score, market_size, initial_investment
        )
        
        return jsonify({
            "success": True,
            "roi_analysis": roi_result,
            "timestamp": datetime.now().isoformat()
        }), 200
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/v1/competitive-analysis', methods=['POST'])
def competitive_analysis():
    """Analyze competitive landscape"""
    try:
        data = request.json
        market_segment = data.get('market_segment', 'B2B SaaS')
        competitors = data.get('competitors', [])
        
        analyzer = CompetitiveIntelligence()
        analysis = analyzer.analyze_competitive_landscape(market_segment, competitors)
        
        return jsonify({
            "success": True,
            "analysis": analysis,
            "timestamp": datetime.now().isoformat()
        }), 200
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({"error": "Endpoint not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({"error": "Internal server error"}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000, host='0.0.0.0')
