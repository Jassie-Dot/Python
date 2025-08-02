# Indexing= Accessing elements of a sequence using [] (indexing operation)
#           [start:end:step]
print()
credit_number="1234-5678-7654-4545"
print(f"Credit card number is: {credit_number}.")
print()
number=int(input("Which Index number you want to print: "))
print(credit_number[number])
print()
print("Now we will print the bunch of numbers.")
starting_number=int(input("Enter the starting number: "))
ending_number=int(input("Enter the ending number: "))
print()
print(f"Printing numbers from {starting_number} - {ending_number}: {credit_number[starting_number:ending_number]}.")