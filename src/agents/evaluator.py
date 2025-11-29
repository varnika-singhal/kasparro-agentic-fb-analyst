class EvaluatorAgent:
    """
    Evaluator Agent:
    Validates InsightAgent hypotheses and attaches confidence scores.
    """

    def __init__(self, config: dict):
        self.config = config

    def evaluate(self, hypotheses: list):
        evaluated = []

        for h in hypotheses:
            text = h["description"].lower()

            # Simple heuristic validation logic
            if "drop" in text or "fatigue" in text:
                confidence = 0.65
            elif "retargeting" in text or "strong" in text:
                confidence = 0.80
            else:
                confidence = 0.70

            h["confidence"] = round(confidence, 2)
            evaluated.append(h)

        return evaluated
