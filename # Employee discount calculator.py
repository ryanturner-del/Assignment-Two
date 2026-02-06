# Employee discount calculator

#Prompt user inputs

salary = float(input("Enter your salary: $ "))
score = float(input("Enter your employee score (0-100): "))

# Bonus percentage based on employee score
# Best employees get 20% bonus, good employees get 15%, average employees get 10%, and below average employees get no bonus.
if 90 <= score <= 100:
    bonus_percentage = 0.20
elif 80 <= score < 90:
    bonus_percentage = 0.15
elif 70 <= score < 80:
    bonus_percentage = 0.10
else:
    bonus_percentage = 0
#calc bonus amt

bonus_amt = salary * (bonus_percentage / 100)

#RESULTS
print(f"Your bonus amount is: ${bonus_amt:.2f}")
print(f"bonus percentage: {bonus_percentage:.2f}%")