import math

a=float(input("Enter side a: "))
b=float(input("Enter side b: "))
print("\n")
print(f"You entered value of side a as: {a} cm.")
print(f"You entered value of side b as: {b} cm.")
print("\n")
c=math.sqrt(pow(a,2)+pow(b,2))
print(f"The Hypo of right angled triangle is: {round(c,1)} cm.")