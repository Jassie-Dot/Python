while True:
    name=input("Enter your full name: ")
    print("The length of name is: ",len(name)) # this will provide the length of the string including spaces 
    print("The co-ordinate of space in your name is: ",name.find(" ")) # This will tell that where is the space in your name.
    print()
    last_occurance=input("Enter the letter though which you want the co-ordinated of last occurence ")
    print(f"The last occurence of the letter which is repeated in name, {name} is: ",name.rfind(last_occurance)) # This will tell the last location of letter which is repeated. 
    print()
    print(f"The captilize version of name, {name} is: ",name.capitalize()) # This will capatalize the first letter of your name.
    print(f"Here is the all letter capatilization of {name}: ",name.upper())
    print(f"Here is the lower version of name {name}: ",name.lower()) # This will lower the character of the name.
    print()
    print(f"Is the name only contains the digit? :- ",name.isdigit()) # this checks that is the name contains any digit.
    print(f"Does the name contains only alphabets? :- ",name.isalpha()) # It will give false if there will space 
    print()
    number_with_dash=input("Enter the number with dash: ")
    result=number_with_dash.count("-")
    print(result)
    number_with_dash=number_with_dash.replace("-"," ")
    print(f"Removing the dash from entered numbers {number_with_dash}.")