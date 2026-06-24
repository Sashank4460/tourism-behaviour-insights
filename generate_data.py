"""Generate realistic tourism portal dataset."""
import pandas as pd
import numpy as np
from faker import Faker
import random, os
from datetime import datetime, timedelta

fake = Faker("en_IN")
np.random.seed(99)
random.seed(99)

destinations = {
    "Goa":           {"state":"Goa",            "type":"Beach",     "avg_cost":12000},
    "Manali":        {"state":"Himachal Pradesh","type":"Hill",      "avg_cost":15000},
    "Jaipur":        {"state":"Rajasthan",       "type":"Heritage",  "avg_cost":10000},
    "Kerala":        {"state":"Kerala",          "type":"Nature",    "avg_cost":18000},
    "Ladakh":        {"state":"J&K",             "type":"Adventure", "avg_cost":25000},
    "Ooty":          {"state":"Tamil Nadu",      "type":"Hill",      "avg_cost":8000},
    "Agra":          {"state":"Uttar Pradesh",   "type":"Heritage",  "avg_cost":9000},
    "Andaman":       {"state":"Andaman",         "type":"Beach",     "avg_cost":30000},
    "Coorg":         {"state":"Karnataka",       "type":"Nature",    "avg_cost":11000},
    "Rishikesh":     {"state":"Uttarakhand",     "type":"Adventure", "avg_cost":7000},
    "Varanasi":      {"state":"Uttar Pradesh",   "type":"Heritage",  "avg_cost":6000},
    "Darjeeling":    {"state":"West Bengal",     "type":"Hill",      "avg_cost":13000},
}

dest_names = list(destinations.keys())
dest_wt    = [0.14,0.12,0.10,0.11,0.09,0.07,0.08,0.06,0.07,0.08,0.05,0.03]

base = datetime(2024, 1, 1)
rows = []

for i in range(3000):
    session_dt = base + timedelta(
        days=random.randint(0, 364),
        hours=random.randint(6, 23),
        minutes=random.randint(0, 59)
    )
    dest   = random.choices(dest_names, weights=dest_wt)[0]
    info   = destinations[dest]
    budget = info["avg_cost"] * random.uniform(0.6, 1.6)
    intent = random.choices(["browsed","enquired","booked"],
                             weights=[0.55, 0.30, 0.15])[0]
    duration = random.randint(2, 14)

    rows.append({
        "session_id":       f"SES{8000+i}",
        "user_name":        fake.name(),
        "session_date":     session_dt.strftime("%Y-%m-%d"),
        "session_hour":     session_dt.hour,
        "destination":      dest,
        "destination_type": info["type"],
        "state":            info["state"],
        "budget_inr":       round(budget, -2),
        "trip_duration_days": duration,
        "booking_intent":   intent,
        "travel_month":     random.choice([1,2,3,4,5,10,11,12]),
        "group_size":       random.randint(1, 8),
        "age_group":        random.choice(["18-24","25-34","35-44","45-54","55+"]),
        "source_device":    random.choice(["Mobile","Desktop","Tablet"]),
    })

df = pd.DataFrame(rows)
os.makedirs("data", exist_ok=True)
df.to_csv("data/tourism_sessions.csv", index=False)
print(f"Generated {len(df)} rows  →  data/tourism_sessions.csv")
