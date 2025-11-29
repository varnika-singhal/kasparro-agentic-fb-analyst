from data_loader import load_data, compute_basic_kpis

df = load_data()

print("\nALL COLUMN NAMES:\n")
print(df.columns.tolist())

kpis = compute_basic_kpis(df)
print("\nBASIC KPIs:")
print(kpis)
