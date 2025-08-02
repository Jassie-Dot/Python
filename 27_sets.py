# Sets are unordered and immutble, but Add/Remove OK, NO duplicats.
fruits={"Apple","Orange","Banana","Pineapple"}
print(fruits)
print(len(fruits)) # we ca find the length of the set
#  NOTE :- we cant create indexing method
fruits.add("Dragon-Fruit") # Adding fruit dragon-fruit
print(fruits)
print(len(fruits))

fruits.remove("Apple")
print(fruits)
print(len(fruits))