# Agent Graph — Kasparro FB Analyst System

## 1. High-Level Architecture

User Query  
↓  
Planner Agent  
↓  
Data Agent  
↓  
Insight Agent  
↓  
Evaluator Agent  
↓  
Creative Agent  
↓  
Reports & Logs

---

## 2. Agent Responsibilities

### 1. Planner Agent
- Converts natural language query into structured execution steps.
- Example:
  "Analyze ROAS drop in last 7 days" → Steps for data loading, trend analysis, validation, creative generation.

---

### 2. Data Agent
- Loads dataset from CSV.
- Computes base KPIs:
  - Spend
  - Revenue
  - CTR
  - CVR
  - ROAS

---

### 3. Insight Agent
- Performs:
  - ROAS trend analysis
  - Segment-level ROAS ranking
  - Low-CTR detection
- Generates structured hypotheses for performance changes.

---

### 4. Evaluator Agent
- Validates system-generated hypotheses.
- Assigns confidence scores to each hypothesis.
- Ensures traceable, explainable diagnostics.

---

### 5. Creative Agent
- Uses insights + low-CTR logic.
- Generates new ad creative:
  - Headline
  - CTA
  - Primary text
  - Marketing angle
- Outputs stored in `reports/creatives.json`.

---

## 3. Orchestration Flow

The Orchestrator controls the full execution:

1. Reads `config/config.yaml`
2. Triggers Planner
3. Executes each agent sequentially
4. Saves:
   - `reports/insights.json`
   - `reports/creatives.json`
   - `reports/report.md`
   - `logs/run_log.json`

---

## 4. Observability

Each run logs:
- Query
- Hypotheses count

Logs stored in:
