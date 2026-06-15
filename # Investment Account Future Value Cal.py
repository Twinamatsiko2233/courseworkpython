# Investment Account Future Value Calculator

# Ask the user how many accounts they want to calculate
num_accounts = int(input("How many investment accounts do you want to calculate? "))

# List to store future values
future_values = []

# Loop through each account
for i in range(1, num_accounts + 1):
    print(f"\nAccount {i}")

    # Get account details
    principal = float(input("Enter principal amount: "))
    rate = float(input("Enter annual interest rate (%): "))
    years = int(input("Enter number of years: "))

    # Calculate future value
    future_value = principal * (1 + rate / 100) ** years

    # Store future value
    future_values.append(future_value)

    # Display result
    print(f"Future Value for Account {i}: {future_value:.2f}")

# Summary Section
print("\n========== SUMMARY ==========")

total_value = 0

for i, value in enumerate(future_values, start=1):
    print(f"Account {i}: {value:.2f}")
    total_value += value

print("-----------------------------")
print(f"Total Final Value of All Accounts: {total_value:.2f}")