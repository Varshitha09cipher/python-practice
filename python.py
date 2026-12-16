# ask for a drink choice and size choice

drink = input("what drink would you like ?(latte , iced tea , iced cofee):")
size = input("what size? (small , medium , large):")

# set base prices on size
if size == "small":
    price = 100.00
elif size == "medium":
    price = 200.00
elif size == "large":
    price = 300.00
    total = price
# ask about oat milk
oat_milk = input("would you like oat milk ?(yes or no):")
if oat_milk == "yes":
    total = price + 15.00
elif oat_milk == "no":
    total = price
print(f"your total would be {total}")
