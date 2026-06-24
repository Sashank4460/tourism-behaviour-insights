"""
Tourism Behaviour & Destination Insights Portal
-------------------------------------------------
Run:  python generate_data.py
      python analysis.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os, warnings
warnings.filterwarnings("ignore")

sns.set_theme(style="whitegrid")
os.makedirs("outputs", exist_ok=True)

# ── 1. LOAD ───────────────────────────────────────────────────────────────────
print("Loading data...")
df = pd.read_csv("data/tourism_sessions.csv")
df["session_date"] = pd.to_datetime(df["session_date"])
df["month"]        = df["session_date"].dt.to_period("M").astype(str)
print(f"  Records : {len(df)}  |  Unique destinations : {df['destination'].nunique()}")

# ── 2. TOP DESTINATIONS ──────────────────────────────────────────────────────
top_dest = df["destination"].value_counts().head(10)
fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.barh(top_dest.index[::-1], top_dest.values[::-1],
               color=sns.color_palette("Blues_d", 10))
ax.bar_label(bars, padding=4)
ax.set_title("Top 10 Most Searched Destinations", fontsize=13, fontweight="bold")
ax.set_xlabel("Sessions"); plt.tight_layout()
plt.savefig("outputs/01_top_destinations.png", dpi=150); plt.close()
print("  Chart 1 saved")

# ── 3. DESTINATION TYPE POPULARITY ───────────────────────────────────────────
type_counts = df["destination_type"].value_counts()
colors = sns.color_palette("Set2", len(type_counts))
fig, ax = plt.subplots(figsize=(8, 5))
wedges, texts, autos = ax.pie(type_counts, labels=type_counts.index,
                               autopct="%1.1f%%", colors=colors, startangle=140,
                               wedgeprops=dict(edgecolor="white"))
ax.set_title("Destination Type Popularity", fontsize=13, fontweight="bold")
plt.tight_layout()
plt.savefig("outputs/02_destination_type.png", dpi=150); plt.close()
print("  Chart 2 saved")

# ── 4. BOOKING INTENT FUNNEL ─────────────────────────────────────────────────
intent = df["booking_intent"].value_counts().reindex(["browsed","enquired","booked"])
colors_f = ["#3498db","#f39c12","#2ecc71"]
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(intent.index, intent.values, color=colors_f)
ax.bar_label(bars, padding=4)
pct_enq  = intent["enquired"] / intent["browsed"] * 100
pct_book = intent["booked"]   / intent["enquired"] * 100
ax.set_title(f"Booking Intent Funnel\n(Browse→Enquiry: {pct_enq:.1f}%  |  Enquiry→Booking: {pct_book:.1f}%)",
             fontsize=12, fontweight="bold")
ax.set_ylabel("Sessions"); plt.tight_layout()
plt.savefig("outputs/03_booking_funnel.png", dpi=150); plt.close()
print("  Chart 3 saved")

# ── 5. BUDGET DISTRIBUTION BY TYPE ───────────────────────────────────────────
fig, ax = plt.subplots(figsize=(11, 6))
for dtype, grp in df.groupby("destination_type"):
    sns.kdeplot(grp["budget_inr"]/1000, ax=ax, label=dtype, linewidth=2)
ax.set_title("Budget Distribution by Destination Type (₹ Thousands)", fontsize=13, fontweight="bold")
ax.set_xlabel("Budget (₹K)"); ax.set_ylabel("Density"); ax.legend()
plt.tight_layout()
plt.savefig("outputs/04_budget_distribution.png", dpi=150); plt.close()
print("  Chart 4 saved")

# ── 6. PEAK TRAVEL MONTHS ────────────────────────────────────────────────────
month_map = {1:"Jan",2:"Feb",3:"Mar",4:"Apr",5:"May",6:"Jun",
             7:"Jul",8:"Aug",9:"Sep",10:"Oct",11:"Nov",12:"Dec"}
travel_month = df["travel_month"].value_counts().sort_index()
travel_month.index = [month_map[m] for m in travel_month.index]

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(travel_month.index, travel_month.values,
       color=sns.color_palette("Blues_d", len(travel_month)))
ax.set_title("Preferred Travel Months", fontsize=13, fontweight="bold")
ax.set_ylabel("Number of Sessions"); plt.tight_layout()
plt.savefig("outputs/05_peak_travel_months.png", dpi=150); plt.close()
print("  Chart 5 saved")

# ── 7. AGE GROUP ANALYSIS ────────────────────────────────────────────────────
age_dest = df.groupby(["age_group","destination_type"]).size().unstack(fill_value=0)
age_dest_pct = age_dest.div(age_dest.sum(axis=1), axis=0) * 100
age_dest_pct.plot(kind="bar", stacked=True, figsize=(11, 6),
                  colormap="Set2")
plt.title("Destination Type Preference by Age Group", fontsize=13, fontweight="bold")
plt.xlabel("Age Group"); plt.ylabel("Percentage (%)")
plt.xticks(rotation=0)
plt.legend(title="Type", bbox_to_anchor=(1.01, 1), loc="upper left")
plt.tight_layout()
plt.savefig("outputs/06_age_group_preference.png", dpi=150); plt.close()
print("  Chart 6 saved")

# ── 8. DEVICE USAGE ──────────────────────────────────────────────────────────
device = df["source_device"].value_counts()
fig, ax = plt.subplots(figsize=(7, 5))
ax.pie(device, labels=device.index, autopct="%1.1f%%",
       colors=["#3498db","#2ecc71","#e67e22"],
       wedgeprops=dict(edgecolor="white"), startangle=140)
ax.set_title("Sessions by Device Type", fontsize=13, fontweight="bold")
plt.tight_layout()
plt.savefig("outputs/07_device_usage.png", dpi=150); plt.close()
print("  Chart 7 saved")

# ── 9. MONTHLY SESSION TREND ─────────────────────────────────────────────────
monthly = df.groupby("month").size().reset_index(name="sessions")
fig, ax = plt.subplots(figsize=(14, 5))
ax.plot(monthly["month"], monthly["sessions"],
        marker="o", linewidth=2.2, color="#1A56A0")
ax.fill_between(monthly["month"], monthly["sessions"], alpha=0.12, color="#1A56A0")
ax.set_title("Monthly Portal Session Volume (2024)", fontsize=13, fontweight="bold")
ax.set_xlabel("Month"); ax.set_ylabel("Sessions")
plt.xticks(rotation=45, ha="right"); plt.tight_layout()
plt.savefig("outputs/08_monthly_sessions.png", dpi=150); plt.close()
print("  Chart 8 saved")

# ── 10. RANKING EXPORT ────────────────────────────────────────────────────────
ranking = df.groupby("destination").agg(
    total_sessions=("session_id","count"),
    bookings=("booking_intent", lambda x: (x=="booked").sum()),
    avg_budget=("budget_inr","mean"),
    avg_duration=("trip_duration_days","mean"),
).reset_index()
ranking["conversion_rate_%"] = (ranking["bookings"]/ranking["total_sessions"]*100).round(1)
ranking = ranking.sort_values("total_sessions", ascending=False)
ranking.to_csv("outputs/destination_ranking.csv", index=False)
print("  destination_ranking.csv exported")

# ── 11. SUMMARY ───────────────────────────────────────────────────────────────
conv = df["booking_intent"].eq("booked").mean() * 100
print(f"\n========  SUMMARY  ========")
print(f"  Total Sessions    : {len(df):,}")
print(f"  Overall Conv. Rate: {conv:.1f}%")
print(f"  Top Destination   : {df['destination'].value_counts().idxmax()}")
print(f"  Top Dest. Type    : {df['destination_type'].value_counts().idxmax()}")
print(f"  Avg Trip Budget   : ₹{df['budget_inr'].mean():,.0f}")
print(f"  Avg Trip Duration : {df['trip_duration_days'].mean():.1f} days")
print(f"  Top Device        : {df['source_device'].value_counts().idxmax()}")
print("===========================")
print("\nAll outputs saved to  outputs/")
