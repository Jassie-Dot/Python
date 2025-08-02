import math

radius=int(input("Enter the value of radius in cm: "))
circumference=2*math.pi*radius
print("\n")
print(f"The value of radius is {radius}cm.")
print("The formula for calculating the circumference of circle is [ 2*pi*r ].")
print("\n")
print(f"The circumference of circle is {round(circumference,2)} cm.")