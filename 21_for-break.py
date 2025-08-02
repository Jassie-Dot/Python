name=str(input("Enter your name: "))
print(f"Welcome {name}.")
for x in range(1,21):
    stop=int(input("Enter the digit where you want to stop the loop in range (1-20): "))
    if x==stop:
        print(f"{name}, The loop will be break at {stop}.")
        break
print(x)