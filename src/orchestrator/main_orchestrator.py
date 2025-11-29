import json
from pathlib import Path
import yaml

# Agent imports
from src.agents.planner import build_plan
from src.agents.evaluator import EvaluatorAgent

# Reusing your existing logic
from src.data_loader import load_data
from src.segment_analysis import analyze_segments
from src.creative_generator import generate_creatives


class Orchestrator:
    """
    Orchestrates:
    Planner → Data → Insight → Evaluator → Creative
    """

    def __init__(self):
        with open("config/config.yaml", "r") as f:
            self.config = yaml.safe_load(f)

    def run(self, user_query: str):

        # -----------------------------
        # 1. PLANNER
        # -----------------------------
        plan = build_plan(user_query)

        # -----------------------------
        # 2. DATA AGENT (your logic)
        # -----------------------------
        df = load_data()

        # -----------------------------
        # 3. INSIGHT AGENT (your logic)
        # -----------------------------
        top_segments = analyze_segments()

        # -----------------------------
        # 4. HYPOTHESES (required)
        # -----------------------------
        hypotheses = [
            {
                "description": "ROAS drop caused by creative fatigue in low-CTR campaigns"
            },
            {
                "description": "Retargeting segments driving strong ROAS"
            }
        ]

        # -----------------------------
        # 5. EVALUATOR AGENT
        # -----------------------------
        evaluator = EvaluatorAgent(self.config)
        validated_hypotheses = evaluator.evaluate(hypotheses)

        # -----------------------------
        # 6. CREATIVE AGENT (your logic)
        # -----------------------------
        Path("reports").mkdir(exist_ok=True)
        generate_creatives("reports/insights.json",
                           "reports/creatives.json")

        # -----------------------------
        # 7. SAVE INSIGHTS
        # -----------------------------
        insights_payload = {
            "query": user_query,
            "plan": plan,
            "validated_hypotheses": validated_hypotheses,
            "top_segments_preview": top_segments.head(5).to_dict(orient="records")
        }

        with open("reports/insights.json", "w", encoding="utf-8") as f:
            json.dump(insights_payload, f, indent=2)

        # -----------------------------
        # 8. LOGGING
        # -----------------------------
        Path("logs").mkdir(exist_ok=True)

        log_payload = {
            "query": user_query,
            "num_hypotheses": len(validated_hypotheses)
        }

        with open("logs/run_log.json", "w", encoding="utf-8") as f:
            json.dump(log_payload, f, indent=2)

        print("✅ Orchestrator run completed successfully.")
