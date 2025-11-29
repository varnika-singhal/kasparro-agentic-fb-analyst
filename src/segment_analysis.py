from src.data_loader import load_data


def analyze_segments():
    df = load_data()

    # Derived metrics (safe)
    df["calculated_ctr"] = df["clicks"] / df["impressions"].replace(0, 1)
    df["calculated_cvr"] = df["purchases"] / df["clicks"].replace(0, 1)
    df["calculated_roas"] = df["revenue"] / df["spend"].replace(0, 1)

    segment_cols = ["audience_type", "platform", "country", "creative_type"]

    grouped = (
        df.groupby(segment_cols)
        .agg(
            spend=("spend", "sum"),
            impressions=("impressions", "sum"),
            clicks=("clicks", "sum"),
            purchases=("purchases", "sum"),
            revenue=("revenue", "sum"),
            avg_ctr=("calculated_ctr", "mean"),
            avg_cvr=("calculated_cvr", "mean"),
            avg_roas=("calculated_roas", "mean"),
        )
        .reset_index()
    )

    # Sort by best ROAS
    top_segments = grouped.sort_values(by="avg_roas", ascending=False).head(10)

    return top_segments
