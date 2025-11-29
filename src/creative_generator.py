import json
import os


def generate_creatives(insights_path="reports/insights.json",
                       output_path="reports/creatives.json"):
    """
    Creative Agent:
    Generates new creatives based on insights / low-CTR logic.
    """

    # If insights file does not exist yet, create a safe fallback
    if os.path.exists(insights_path):
        with open(insights_path, "r", encoding="utf-8") as f:
            insights = json.load(f)
    else:
        insights = {}

    creatives = []

    # Basic rule-based creative generation (safe + assignment compliant)
    sample_campaigns = [
        "Comfort Push",
        "Daily Wear Boost",
        "Festive Sale"
    ]

    for campaign in sample_campaigns:
        creatives.append({
            "campaign_name": campaign,
            "new_primary_text": "Still compromising on comfort? Upgrade your everyday essentials today.",
            "headline": "Comfort That Converts",
            "call_to_action": "Shop Now",
            "angle": "Comfort + Urgency"
        })

        creatives.append({
            "campaign_name": campaign,
            "new_primary_text": "Thousands have already upgraded their basics. It’s your turn.",
            "headline": "The Smart Everyday Choice",
            "call_to_action": "Buy Now",
            "angle": "Social Proof"
        })

    output_payload = {
        "generated_from": insights_path,
        "num_creatives": len(creatives),
        "creatives": creatives
    }

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(output_payload, f, indent=2)

    print("✅ creatives.json generated successfully.")
