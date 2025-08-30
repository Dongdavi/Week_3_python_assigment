# Function to calculate discount
def calculate_discount(price, discount_percent):
    """Return final price after discount if discount >= 20%, else return original price."""
    if discount_percent >= 20:
        return price - (price * discount_percent / 100)
    return price

# Main program
try:
    price = float(input("Enter the original price of the item: "))
    discount_percent = float(input("Enter the discount percentage: "))

    final_price = calculate_discount(price, discount_percent)

    if final_price < price:
        print(f"Discount applied! Final price: {final_price:.2f}")
    else:
        print(f"No discount applied. Final price: {final_price:.2f}")

except ValueError:
    print("Invalid input! Please enter numeric values only.")
