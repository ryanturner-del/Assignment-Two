# Loan risk calculator

# User inputs
credit_score = int(input("Enter your credit score: "))
annual_income = float(input("Enter your annual income: $"))

# Classify the risk category
# A credit score of 750 or above and an annual income of $50,000 or more is considered low risk.
# Credit of 750 is generally good on fico
if credit_score >=750 and annual_income >= 50000:
    risk_category = "Low Risk"
elif credit_score >= 650 and annual_income >= 30000:
    risk_category = "Medium Risk"
else:
    risk_category = "High Risk"

# Display the risk category
print(f"Your loan risk category is: {risk_category}")