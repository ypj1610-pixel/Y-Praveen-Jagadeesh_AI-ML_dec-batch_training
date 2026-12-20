amount = float(input("enter order amount in rupees"))
membership_status = input("are you a member? (yes/no): ")
membership = membership_status.lower()
amount_validity = (0 <= amount <= 100000)

if (amount_validity):
  if(amount >= 5000):
    discount_percent = 15
  
  elif(membership == "yes" and 2000 <= amount < 5000):
    discount_percent = 10

  else:
    discount_percent = 0

  discount_amount = amount * discount_percent/100
  final_amount = amount - discount_amount
  print("Original Amount: ₹", amount)
  print("Discount Percentage:", discount_percent, "%")
  print("Discount Amount: ₹", discount_amount)
  print("Final Payable Amount: ₹", final_amount)
  if discount_percent> 0:
    print("Eligibility Status: Eligible")  
  else:
    print("Eligibility Status: Not Eligible")

else:
  print("Invalid order amount")
