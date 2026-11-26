# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### 1. Installation

```bash
# Navigate to project
cd startup-validator

# Install dependencies
pip install -r requirements.txt
```

### 2. Run Example

```bash
# See the system in action
python example.py
```

### 3. Validate Your Own Idea

#### Option A: Interactive Mode
```bash
python src/main.py
```
Just answer the prompts!

#### Option B: From JSON File
```bash
# Create idea.json
{
    "name": "MyStartup",
    "description": "What does it do?",
    "target_market": "B2B SaaS",
    "problem_statement": "Problem being solved",
    "solution": "Your solution",
    "revenue_model": "How you make money",
    "target_customers": ["Customer 1", "Customer 2"],
    "team_experience": "Team background"
}

# Run validation
python cli.py --file idea.json
```

#### Option C: REST API
```bash
# Start API server
python api.py

# In another terminal, send request
curl -X POST http://localhost:5000/api/v1/validate \
  -H "Content-Type: application/json" \
  -d '{
    "name": "MyStartup",
    "description": "...",
    "target_market": "B2B SaaS"
  }'
```

#### Option D: Python Code
```python
from src.core.validator import StartupValidator

validator = StartupValidator()
result = validator.validate_idea({
    "name": "MyStartup",
    "description": "AI platform for...",
    "target_market": "B2B SaaS",
    "problem_statement": "Companies struggle with...",
    "solution": "Our platform uses AI to..."
})

# Access results
print(result.feasibility_scores.overall_score)
print(result.recommendation)
```

### 4. Interpret Results

**Overall Score Guide:**
- **8-10**: GO - High potential startup
- **6-8**: PROCEED WITH CAUTION - Validate further
- **4-6**: PIVOT - Rethink approach
- **0-4**: NO-GO - Consider different idea

---

## 📊 What You Get

### Feasibility Scores
Ratings across 4 dimensions:
- Technical Feasibility
- Market Feasibility
- Financial Feasibility
- Team Feasibility

### Market Analysis
- Total Addressable Market (TAM)
- Growth potential
- Identified market gaps
- Competitive landscape

### Risk Assessment
- Market risks
- Technical risks
- Team/execution risks
- Competitive risks
- Funding risks

### Investor Insights
- Executive summary
- Go/No-Go recommendation
- Confidence score
- Key metrics

---

## 💡 Example Ideas to Validate

### Tech Startup
```json
{
    "name": "HealthTech AI",
    "description": "AI platform for early disease detection",
    "target_market": "B2B Healthcare"
}
```

### B2B SaaS
```json
{
    "name": "AutoScale",
    "description": "Cloud cost optimization for enterprises",
    "target_market": "B2B SaaS"
}
```

### Consumer App
```json
{
    "name": "FitBuddy",
    "description": "AI personal fitness coach",
    "target_market": "B2C Mobile"
}
```

---

## 🔧 Customization

### Add More Details for Better Analysis

The more information you provide, the better the analysis:

```python
{
    # Required
    "name": "...",
    "description": "...",
    "target_market": "...",
    
    # Recommended (improve scores)
    "problem_statement": "...",
    "solution": "...",
    "revenue_model": "...",
    
    # Optional (enable advanced analysis)
    "target_customers": [...],
    "team_experience": "..."
}
```

### Export Formats

```python
from src.utils.helpers import ReportFormatter

result_dict = result.dict()

# JSON
json_report = ReportFormatter.to_json(result_dict)

# Markdown
md_report = ReportFormatter.to_markdown(result_dict)

# HTML
html_report = ReportFormatter.to_html(result_dict)
```

---

## 📚 Learn More

- **README.md** - Project overview
- **DOCUMENTATION.md** - Technical details
- **example.py** - Full working example
- **PROJECT_SUMMARY.md** - Complete feature list

---

## ❓ FAQ

**Q: How long does validation take?**
A: Less than 2 seconds

**Q: What if I have incomplete information?**
A: Provide what you can - the system will give feedback on what's missing

**Q: Can I integrate this with my own system?**
A: Yes! Use the Python library, REST API, or CLI

**Q: How is the score calculated?**
A: Weighted average of 4 dimensions (Technical, Market, Financial, Team)

**Q: Can I customize the weights?**
A: Yes, edit config.py to adjust FEASIBILITY_WEIGHTS

---

## 🎯 Next Steps

1. **Validate** your startup idea
2. **Review** the recommendations
3. **Address** the identified risks
4. **Iterate** on your idea
5. **Export** the report for investors

---

Good luck with your startup! 🚀
