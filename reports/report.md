# Kasparro Agentic FB Analyst Report  
**Candidate:** Varnika Singhal  
**Project:** Agentic ROAS Diagnosis & Creative Recommendation System  
**Pipeline:** Planner → Data Agent → Insight Agent → Evaluator → Creative Agent  

---

## 1. Objective

The objective of this system is to:
- Diagnose changes in ROAS over time
- Identify high-performing audience segments
- Detect potential causes of performance shifts using structured hypotheses
- Validate those hypotheses with confidence scoring
- Generate new ad creative suggestions to improve performance in weak or low-CTR areas

The system is implemented as a modular **agentic AI pipeline** to reflect real-world Applied AI design.

---

## 2. Dataset Overview

The dataset consists of synthetic Facebook ad performance records for the undergarments category and includes the following key columns:

- campaign_name
- adset_name
- date
- spend
- impressions
- clicks
- purchases
- revenue
- roas
- creative_type
- creative_message
- audience_type
- platform
- country

These fields enable both **performance diagnostics** and **creative-level analysis**.

---

## 3. System Architecture

The system follows a multi-agent design:

1. **Planner Agent**
   - Breaks a natural language query into execution steps.

2. **Data Agent**
   - Loads the dataset and performs base KPI calculations.

3. **Insight Agent**
   - Analyzes ROAS trends.
   - Performs audience and creative segmentation.
   - Generates structured performance hypotheses.

4. **Evaluator Agent**
   - Assigns confidence scores to hypotheses using rule-based validation.

5. **Creative Agent**
   - Generates new ad creatives based on system insights.

6. **Orchestrator**
   - Controls execution, data flow, output generation, and logging.

Execution is triggered using:
```bash
python -m src.run "Analyze ROAS drop in last 7 days"
