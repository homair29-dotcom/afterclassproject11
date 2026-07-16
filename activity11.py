print("Welcome to the art supplies store")

# Get user input
price_per_item = float(input("Enter the price per art item in dollars: "))
items_bought = int(input("Enter the number of art items bought: "))

# Function to calculate total cost
def calculate_total(price, items):
    return price * items

# Calculate and round total cost
total_cost = calculate_total(price_per_item, items_bought)
rounded_total = round(total_cost, 2)

# Get payment amount
amount_paid = float(input("Enter the amount paid by the customer: "))

# Function to calculate change
def calculate_change(paid, total):
    return paid - total

# Calculate and round change
change_due = calculate_change(amount_paid, rounded_total)
rounded_change = round(change_due, 2)

# Function for thank you message
def thank_you_message(items):
    if items >= 5:
        return "Great choice! You picked many art supplies for your project."
    else:
        return "Thanks for shopping at the art supplies store."

closing_message = thank_you_message(items_bought)

# Print bill
print()
print("===== ART SUPPLIES BILL =====")
print("Price Per Item: $", price_per_item)
print("Items Bought:", items_bought)
print("Total Cost: $", rounded_total)
print("Amount Paid: $", amount_paid)
print("Change Due: $", rounded_change)
print(closing_message)
print("=============================")