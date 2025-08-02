#  collections= single "variable" used to store multiple values.
#  List= [] ordered and changable. Duplicates OK.
#  Set= {} unordered and immutable, but Add/Remove OK. NO duplicates.
#  Tuples= () ordered and unchangable. Duplicates OK. FASTER

# while True:
fruit=["apple", "orange","Coconut"]
value=int(input("Enter the value: "))
print(fruit[value])
    
fruit.append("Pineapple") # Adding fruit named pineapple.
print(fruit)
print(len(fruit))
fruit.remove("apple") # Removing fruit named apple.
print(fruit)
print(len(fruit))