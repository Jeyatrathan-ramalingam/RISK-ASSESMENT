"""Rule-based customer risk scoring."""
import pandas as pd

# factor: (weight %, points). Illustrative assumptions.
RULES = {"customer_type": (15, {"Salaried":1,"Company":2,"Trust / SPV":3}),
 "country_risk": (20, {"Low":1,"Medium":2,"High":3}),
 "product": (15, {"Savings":1,"Loan":2,"Trade finance":3}),
 "channel": (10, {"Branch":1,"Online":2,"Third party":3}),
 "pep": (15, {"No":1,"Yes":3}),
 "adverse_media": (15, {"None":1,"Minor":2,"Serious":3}),
 "source_of_funds": (10, {"Verified":1,"Partly verified":2,"Unclear":3})}

df = pd.read_csv("customers.csv", keep_default_na=False)
points = sum(df[col].map(p) * w for col, (w, p) in RULES.items())
if points.isna().any():
    raise ValueError("Unknown value in customers.csv")
df["score"] = points / 100

def rating(r):
    if r.sanctions_match == "Yes": return "Prohibited"
    if r.pep == "Yes" or r.score >= 2.2: return "High"
    if r.score >= 1.6: return "Medium"
    return "Low"

df["rating"] = df.apply(rating, axis=1)
df["action"] = df.rating.map({"Low":"Basic due diligence","Medium":"Standard due diligence",
    "High":"Enhanced due diligence","Prohibited":"Stop and escalate"})
df.to_csv("scored_customers.csv", index=False)
print(df.rating.value_counts())
