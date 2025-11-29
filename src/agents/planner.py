def build_plan(user_query: str):
    """
    Planner Agent:
    Breaks the user query into structured steps
    for the agentic pipeline.
    """

    plan = {
        "query": user_query,
        "steps": [
            {
                "step_id": 1,
                "agent": "DataAgent",
                "task": "Load dataset and compute basic KPIs"
            },
            {
                "step_id": 2,
                "agent": "InsightAgent",
                "task": "Analyze ROAS trend over time using date"
            },
            {
                "step_id": 3,
                "agent": "InsightAgent",
                "task": "Identify top-performing audience segments by ROAS"
            },
            {
                "step_id": 4,
                "agent": "InsightAgent",
                "task": "Detect low-CTR campaigns and generate hypotheses"
            },
            {
                "step_id": 5,
                "agent": "EvaluatorAgent",
                "task": "Validate hypotheses and assign confidence scores"
            },
            {
                "step_id": 6,
                "agent": "CreativeAgent",
                "task": "Generate new creatives for low-CTR campaigns"
            }
        ]
    }

    return plan
