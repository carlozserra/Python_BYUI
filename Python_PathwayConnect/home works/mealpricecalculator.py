#I tried adding variables with "if" but it didn't work well, so I added an extra donation charity request
# which is automatically subtracted in change.
c_meal = float(input("what is the price of a child's meal? "))
a_meal = float(input("what is the price of an adult's meal? "))
children = int(input("how many children are there? "))
adults = int(input("how many adults are there? "))
result = adults * a_meal + children * c_meal
print() #working well^
print(f"Subtotal: $ {result:.2f}") 
print() #working well^
sales_tax_rate = float(input("what is the sales tax rate? "))
str_result = (sales_tax_rate * result / 100)
print(f"sales tax: $ {str_result:.2f}")
total = result + str_result
print(f"total: $ {total:.2f}")
print()
amount = float(input("what is the payment amount? "))
donation = float(input("How much would you like to donate to charity? "))
change = amount - total - donation
print(f"Change: $ {change:.2f}")