print()
name = input("Enter your name: ")
print()
print(f"Welcome to the shopping cart, {name}.")

foods = []
prices = []
total = 0

print(f"\n{name}, Enter the food you want to buy:")
print("If you want to quit, enter 'q'.")
while True:
    food = input("Food: ")

    if food.lower() == "q":
        break
    price=int(input(f"Price of {food}: $"))
    foods.append(food)
    prices.append(price)
    total += price
    print(f"{food} = ${price}")

print("\n---------- Your Cart ----------")
for i in range(len(foods)):
    print(f"{foods[i]} = ${prices[i]}")
print("-------------------------------")
print(f"Total = ${total}")
