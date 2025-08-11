def calculate_discount(price, discount_percent):
#Return final price after applying discount if >= 20%.180
    if discount_percent >= 20:
        return price - (price * discount_percent / 100)
    return price

# Get user input
price = float(input("Enter the original price: "))
discount = float(input("Enter the discount percentage: "))

# Calculate and display result
final_price = calculate_discount(price, discount)
print(f"Final Price: {final_price:.2f}")
