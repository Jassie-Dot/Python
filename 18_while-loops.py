#while loop= executes si=ome code WHILE some condition remains true

name=input("Enter your name: ")

while name=="":
    print("You did't entered anything...")
    name=input("Enter your name: ")
print(f"Hello, {name}..")