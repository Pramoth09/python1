def calculate_eb_bill(units):
    total_bill = 0

    if units <= 100:
        total_bill = 0  # Often the first 100 units are free
    elif units <= 200:
        total_bill = (units - 100) * 2.25 + 20 # Example: $2.25 per unit + fixed charge
    elif units <= 500:
        total_bill = (100 * 2.25) + (units - 200) * 4.50 + 30
    else:
        total_bill = (100 * 2.25) + (300 * 4.50) + (units - 500) * 6.00 + 50

    return total_bill

# User Input
try:
    user_units = float(input("Enter the total units consumed: "))
    if user_units < 0:
        print("Units cannot be negative.")
    else:
        amount = calculate_eb_bill(user_units)
        print(f"--- Electricity Bill ---")
        print(f"Units Consumed: {user_units}")
        print(f"Total Amount Payable: ${amount:.2f}")
except ValueError:
    print("Invalid input. Please enter a numeric value for units.")