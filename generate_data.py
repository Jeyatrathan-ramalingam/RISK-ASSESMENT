"""Creates synthetic (fake) customer data."""
import csv, random
random.seed(42)
cols = {"customer_type": (["Salaried","Company","Trust / SPV"], [55,30,15]),
 "country_risk": (["Low","Medium","High"], [55,30,15]),
 "product": (["Savings","Loan","Trade finance"], [50,30,20]),
 "channel": (["Branch","Online","Third party"], [45,35,20]),
 "pep": (["No","Yes"], [95,5]),
 "adverse_media": (["None","Minor","Serious"], [75,17,8]),
 "source_of_funds": (["Verified","Partly verified","Unclear"], [65,23,12]),
 "sanctions_match": (["No","Yes"], [99,1])}
with open("customers.csv","w",newline="") as f:
    w = csv.writer(f)
    w.writerow(["customer_id", *cols])
    for i in range(1,501):
        w.writerow([f"C{i:04}", *(random.choices(v,p)[0] for v,p in cols.values())])
