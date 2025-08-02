# We will make a program to find the area of circle.
while True:
    name=str(input("Enter your name: "))
    print("\n")
    print(f"Welcome to circle's area finder, Mr.{name}.")
    print("\n")
    radius=float(input("Enter the value of radius: "))
    print(f"The value entered is: {radius} cm.")
    area=3.14*radius*radius
    print("\n")
    print(f"{name}, The area of circle is: {area} cm^2.")