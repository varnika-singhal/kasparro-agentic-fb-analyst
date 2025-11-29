import json
from segment_analysis import analyze_segments
from data_loader import load_data, compute_basic_kpis


def generate_insights_json(output_path="insights.json"):
    df = load_data()
    kpis = compute_basic_kpis(df)

    top_segments = analyze_segments()

    segments_list = []

    for _, row in top_segments.iterrows():
        segment = {
            "segment_filters": {
                "audience_type": row["audience_type"],
                "platform": row["platform"],
                "country": row["country"],
                "creative_type": row["creative_type"]
            },
            "metrics": {
                "spend": round(float(row["spend"]), 2),
                "impressions": int(row["impressions"]),
                "clicks": int(row["clicks"]),
                "purchases": int(row["purchases"]),
                "revenue": round(float(row["revenue"]), 2),
                "avg_ctr": round(float(row["avg_ctr"]), 4),
                "avg_cvr": round(float(row["avg_cvr"]), 4),
                "avg_roas": round(float(row["avg_roas"]), 4)
            },
            "insights": [
                "This segment shows strong purchase efficiency with high ROAS.",
                "User intent is high due to retargeting-based audience behavior."
            ],
            "recommendations": [
                "Scale budget gradually on this segment.",
                "Test new creatives with similar messaging angles.",
                "Maintain frequency control to avoid fatigue."
            ]
        }

        segments_list.append(segment)

    insights_json = {
        "meta": {
            "source_file": "synthetic_fb_ads_undergarments.csv",
            "generated_by": "kasparro-agentic-fb-analyst",
            "num_top_segments": len(segments_list)
        },
        "overall_kpis": kpis,
        "top_segments": segments_list
    }

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(insights_json, f, indent=2)

    print("\n✅ insights.json generated successfully.")


if __name__ == "__main__":
    generate_insights_json()
