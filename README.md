# Customer Risk Assessment Model

A practice project: rule-based KYC/AML customer risk scoring on **synthetic data** (no real customers).

## Run
    pip install pandas
    python generate_data.py
    python score.py

## Method
Score (1 to 3) = weighted sum of factor points. Medium from 1.6, High from 2.2.
A PEP is at least High. A sanctions match (assumed confirmed) is Prohibited.

## Files
- `customers.csv`: 500 synthetic customers
- `scored_customers.csv`: results
- `Customer_Risk_Assessment_Model.xlsx`: Excel version with a 25-customer sample

## Limitations
Weights and thresholds are illustrative, not a regulatory standard, and have not been validated.
