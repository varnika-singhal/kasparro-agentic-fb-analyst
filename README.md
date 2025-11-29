# Kasparro Agentic Facebook Ads Analyst

This project implements an **agent-style analytics pipeline** to analyze Facebook ad performance data and automatically generate **marketing insights, ROAS diagnosis, and ad creatives** using a modular agentic architecture.

---

## 📂 Project Structure

kasparro-agentic-fb-analyst-varnika-singhal  
│  
├─ config  
│   └─ config.yaml  
│  
├─ data  
│   └─ synthetic_fb_ads_undergarments.csv  
│  
├─ logs  
│   └─ run_log.json  
│  
├─ prompts  
│  
├─ reports  
│   ├─ insights.json  
│   ├─ creatives.json  
│   └─ report.md  
│  
├─ src  
│   ├─ __init__.py  
│   ├─ run.py  
│   ├─ data_loader.py  
│   ├─ segment_analysis.py  
│   ├─ creative_generator.py  
│   │  
│   ├─ agents  
│   │   ├─ __init__.py  
│   │   ├─ planner.py  
│   │   └─ evaluator.py  
│   │  
│   └─ orchestrator  
│       ├─ __init__.py  
│       └─ main_orchestrator.py  
│  
├─ tests  
│  
├─ agent_graph.md  
├─ README.md  
└─ requirements.txt  

---

## ⚙️ Setup Instructions

1. (Optional) Create a virtual environment  
2. Install dependencies:

```bash
pip install -r requirements.txt

▶️ Run Command
python -m src.run "Analyze ROAS drop in last 7 days"

📄 Outputs

After running the command, the following files are generated automatically:

reports/insights.json

reports/creatives.json

reports/report.md

logs/run_log.json

✅ Features

Agent-based ROAS analysis

Audience and creative segmentation

Hypothesis generation and validation

Automated creative generation

Full execution logging

🏷️ Version
v1.0