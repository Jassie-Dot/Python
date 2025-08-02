while True:
    name=str(input("Enter your name: "))
    print(f"Welcome, {name}")
    print("\n")
    age=int(input(f"Enter your age, {name}: "))
    print("\n")
    if age<=0:
        print(f"You didn't even born, {name}.")
    elif age>=18 and age<=100:
        print(f"You can drive, {name}.")
    elif age>=100:
        print(f"You can't drive, {name}.")
    # else:
    #     print(f"You did't entered anything, {name}.")
    elif age<18:
        print(f"You cant drive.")
    else:
        print("You did'nt enter anuthing")
        
          