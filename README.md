# WeekThreeAssignment-Functions
# Discount Calculator

A simple Python program that calculates the final price of an item after applying a discount, only if the discount is 20% or higher.

## Features
- Takes the original price and discount percentage as input.
- Applies the discount only if it is **20% or higher**.
- Returns the original price if the discount is below 20%.
- Outputs the final price with two decimal places.

## How It Works
1. The program defines a function `calculate_discount(price, discount_percent)`:
   - If `discount_percent` is **20 or more**, it subtracts the discount from the price.
   - Otherwise, it returns the original price.
2. The user is prompted to enter:
   - **Original price** (float)
   - **Discount percentage** (float)
3. The program prints the final price.
