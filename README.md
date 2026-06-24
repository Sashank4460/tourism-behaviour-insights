# ✈️ Tourism Behaviour & Destination Insights Portal

> **Tech Stack:** Python · Pandas · NumPy · Seaborn · Matplotlib

Behavioural analysis on a 3,000-record tourism portal session dataset. Tracks user journeys from browsing → enquiry → booking, with destination popularity rankings, budget analysis, and peak travel window detection.

---

## 🔍 What This Project Does

- Generates 3,000 portal sessions across 12 Indian destinations with realistic user behaviour
- Analyses full booking funnel: Browse → Enquiry → Booking conversion rates
- Ranks destinations by traffic, conversion rate, average budget, and trip duration
- Identifies peak travel months, preferred device types, and age-group preferences

---

## 📁 Project Structure

```
tourism-insights/
├── data/
│   └── tourism_sessions.csv
├── outputs/
│   ├── 01_top_destinations.png
│   ├── 02_destination_type.png
│   ├── 03_booking_funnel.png
│   ├── 04_budget_distribution.png
│   ├── 05_peak_travel_months.png
│   ├── 06_age_group_preference.png
│   ├── 07_device_usage.png
│   ├── 08_monthly_sessions.png
│   └── destination_ranking.csv
├── generate_data.py
├── analysis.py
├── requirements.txt
└── README.md
```

---

## ⚙️ How to Run

```bash
pip install -r requirements.txt
python generate_data.py
python analysis.py
```

---

## 📈 Key Insights

| Metric | Finding |
|---|---|
| Top Destination | Goa (highest session volume) |
| Overall Conversion | ~15% of sessions result in booking |
| Peak Travel Months | Oct–Dec and Jan–Feb (winter season) |
| Top Device | Mobile (~60% of sessions) |
| Avg Trip Budget | ₹14,000–₹16,000 per session |

---

## 🛠 Requirements

```
pandas
numpy
matplotlib
seaborn
faker
```
