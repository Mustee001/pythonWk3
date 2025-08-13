# define the function
def calculate_discount(price, discount_percent):
    
    # Hints
    note = "Discount percent must be 20% or above before it can be applied"
    print(f"HINT: {note}")
    
    # Show Values
    print(f"Main price: {price}")
    print(f"Discount: {discount_percent}%")
    
    # calculate the discount amount
    discount_amount = (discount_percent / 100) * price
   
    # Apply conditions
    if discount_percent >= 20:
        final_price = price - discount_amount
        return f"Final price with discount: {final_price}"
    else:
        return f"Discount is less than 20%, pay: {price}"

# Main program
price = float(input("Enter sale price: "))
discount = float(input("Enter discount: "))

result = calculate_discount(price, discount)

print(result)