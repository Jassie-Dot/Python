import math

name=str(input("Enter your name to use this program."))
print("\n")
print(f"Welcome, {name}")
print("This program is designed to find the area of a circle.")
print("\n")
radius=float(input("Enter the value of radius: "))
print(f"You entered radius value: {radius} cm.")
area=math.pi*pow(radius,2)
print("\n")
print(f"{name}, The area of the circle is {round(area,2)} cm^2.")