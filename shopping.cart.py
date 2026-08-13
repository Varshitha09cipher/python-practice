# excercise 2 shopping cart program

item = input("what would you like to buy ?: ")
price = float(input("what is the price ?:"))
quantity = int(input("how many would you like?: "))
total = price * quantity

print(f"you have bought {quantity} × {item}/s")
print(f"the total would be: ${total}")
