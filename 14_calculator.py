while True:
    name=str(input("Enter your name: "))
    print()
    print(f"Welcome to the program of calculator...")
    print()
    num1=int(input("Enter the first number: "))
    num2=int(input("Enter the second number: "))
    print()
    print(f"Number 1: {num1}.")
    print(f"Number 2: {num2}.")
    print()
    add=num1+num2
    sub=num1-num2
    div=num1/num2
    mul=num1*num2
    op=str(input(f"{name}, Enter the operation you want to to with these numbers ~ (+, -, *, /) or (Add, Sub, Multiply, Divide.): "))
    print()
    if op=="+" or op=="add" or op=="Add" or op=="ADD":
        print(f"Performing addition, {name}...")
        print(f"The addition of {num1} and {num2} is: {add}.")
        print()
    elif op=="-" or op=="sub" or op=="Sub" or op=="SUB":
        print(f"Performing Subraction, {name}....")
        print(f"The subraction of {num1} and {num2} is: {sub}.")
        print()
    elif op=="*" or op=="multiply" or op=="Multiply":
        print(f"Performing multiplication, {name}....")
        print(f"The multiplication of {num1} and {num2} is: {mul}.") 
        print()
    elif op=="/" or op=="divide" or op=="Divide":
        print(f"Performing division, {name}....")
        print(f"The division of {num1} and {num2} is: {div}.")
        print()
    else:
        print("<<<< INVALID OPERATION >>>>")
        print()
    