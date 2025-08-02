# if= Do some code only IF some condition is true.
#     Else do something else

while True:
    age = int(input("Enter your age."))

    if age >= 18:
        print(f"Your age is: {age}.")
        print("You can apply for creit card.")
    elif age<=0:
        print("You haven't even born yet.")
    else:
        print(f"Your age is: {age}, your age must be minimum 18 or greater.")
        print("You cannot apply for credit card.")
 