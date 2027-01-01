import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/who_coronavirus_summary.csv")

print("=== WHO Coronavirus Dataset Summary ===")
print(df[["disease", "first_identified_year", "estimated_cfr_percent", "global_deaths_reported"]])

plt.figure(figsize=(8, 5))
plt.bar(df["disease"], df["estimated_cfr_percent"], color=["#e67e22", "#c0392b", "#2980b9"])
plt.title("Estimated Case Fatality Rate (%) — SARS vs. MERS vs. COVID-19", fontsize=12)
plt.ylabel("Case Fatality Rate (%)")
plt.xlabel("Disease")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("cfr_comparison.png", dpi=150)
print("\nSaved: cfr_comparison.png")

highest_cfr = df.loc[df["estimated_cfr_percent"].idxmax()]
highest_deaths = df.loc[df["global_deaths_reported"].idxmax()]
print(f"\n- Highest Case Fatality Rate: {highest_cfr['disease']} ({highest_cfr['estimated_cfr_percent']}%)")
print(f"- Highest Total Global Deaths: {highest_deaths['disease']} ({highest_deaths['global_deaths_reported']:,})")
