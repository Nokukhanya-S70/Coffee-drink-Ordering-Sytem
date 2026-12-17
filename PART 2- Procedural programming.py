#PART 2: PROCEDURAL PROGRAMMING
#Constants
price_per_coffee = 35
discount_rate = 0.10

#Function: capture_order, variables and input
def capture_order():
    customer_name = input("Enter your name: ")
    quantity = int(input("Enter the number of coffees ordered: "))
    return customer_name, quantity

#Function: calculate_total (quantity), Selection and Arithmetic operators
def calculate_total(quantity):
    total_cost = price_per_coffee*quantity

    if quantity >= 10:
        discount = total_cost * discount_rate
    else:
        discount = 0

    final_amount_payable = total_cost - discount
    return total_cost, discount, final_amount_payable

#Function: display_receipt() and output
def display_receipt (customer_name, quantity, total_cost, discount, final_amount_payable):
    print("\n=====BREW HAVEN ORDER SUMMARY=====")
    print(f"Customer Name: {customer_name}")
    print(f"Coffees Ordered: {quantity}")
    print (f"Price per Coffee: R{price_per_coffee}")
    print(f"Total Cost: R{int(total_cost)}")
    print(f"Discount: R{int(discount)}")
    print(f"Final Amount Payable: R{int(final_amount_payable)}")
    print("==============ENJOY!==============\n")

#Repitition
while True: 
    customer_name, quantity = capture_order()

    total_cost, discount, final_amount_payable =calculate_total(quantity)
    display_receipt(customer_name, quantity, total_cost, discount, final_amount_payable)

    cont = input("Do you want to process another customer? (Y/N):" ) .lower()
    if cont != "yes" and cont != "y":
        print("Order Completed!")
        break


    