# Variable = A container for a value (string,integer,float,boolean)
#            A variable behaves as if it was the value i contains

# These are Strings
first_name="Jaskaranveer"
last_name="Singh"
food="Pizza"
email="Jassie.0891@gmail.com"

print(f"Hello {first_name}, This is your first name.")
print(f"Your last name is {last_name}.")
print(f"Your full name is {first_name} {last_name}")
print(f"You like {food}.")
print(f"Your E-mail is {email}.\n")

#Integer
age=18
quantity=3
num_of_students=30

print(f"Your are {age} years old.")
print(f"You are buying {quantity} items from mart.")
print(f"Your class has {num_of_students} students.\n")

# Float
price=10.99
gpa=3.2
diatsnce=5.5

print(f"The price is {price} dollars.")
print(f"Your GPA is {gpa}.")
print(f"You ran {diatsnce}km.\n")

# Booleans
is_student=True
for_sale=True

print(f"Are you a student?: {is_student}.")

if is_student:
    print("You are a student.")
else:
    print("You are not a student.")
    
if for_sale:
    print("That item is for sale.")
else:
    print("That item is not for sale.")