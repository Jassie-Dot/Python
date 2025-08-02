# Create a shopping cart program
while True:
    item=input("What item would you like to buy: ")
    price=float(input("What is the price: "))
    quantity=int(input("How many would you like: "))
    total=price*quantity
    print(total)