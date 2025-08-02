# Print the pattern making a rectangle 

rows=int(input("Enter the number of rows: "))
columns=int(input("Enter the number of columns: "))
symbol=str(input("Enter the symbol with which you want to print a rectangle: "))

for x in range(rows):
    for y in range(columns):
        print(symbol,end="")
    print()