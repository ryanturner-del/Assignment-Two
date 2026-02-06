#Customer Discount

#Prompt user inputs

purcahse_amt = float(input("Enter the purchase amount: "))
membership_status = input("Are you a member? (yes/no): ").strip().lower()

#Determine discount rate
#Maybe the higher the purchase amount, the higher the discount. Members get better discounts than non-members.
if membership_status == 'yes':
    if purcahse_amt > 100:
        discount_rate = 0.10
    else:
        discount_rate = 0.05

else:
    if purcahse_amt > 150:
        discount_rate = 0.20
    else:
        discount_rate = 0.0

#Calc final price
discount_amount = purcahse_amt * discount_rate
final_price = purcahse_amt - discount_amount

#PRINT
print(f"Discount Amount: ${discount_amount:.2f}")
print(f"Final Price after Discount: ${final_price:.2f}")