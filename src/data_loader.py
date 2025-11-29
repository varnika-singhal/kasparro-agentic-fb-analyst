import pandas as pd

DATA_PATH = r"C:\Users\HP\Desktop\kasparro-agentic-fb-analyst-varnika-singhal\data\synthetic_fb_ads_undergarments.csv"


def load_data():
    df = pd.read_csv(DATA_PATH)
    return df


def compute_basic_kpis(df):

    # Recalculate safely even if some values exist
    df["calculated_ctr"] = df["clicks"] / df["impressions"].replace(0, 1)
    df["calculated_roas"] = df["revenue"] / df["spend"].replace(0, 1)
    df["calculated_cvr"] = df["purchases"] / df["clicks"].replace(0, 1)

    kpis = {
        "total_spend": float(df["spend"].sum()),
        "total_revenue": float(df["revenue"].sum()),
        "total_impressions": int(df["impressions"].sum()),
        "total_clicks": int(df["clicks"].sum()),
        "total_purchases": int(df["purchases"].sum()),

        "overall_ctr": float(df["calculated_ctr"].mean()),
        "overall_cvr": float(df["calculated_cvr"].mean()),
        "overall_roas": float(df["calculated_roas"].mean())
    }

    return kpis
