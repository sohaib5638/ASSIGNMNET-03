#From the given list:
#Gadgets = [“Mobile”, “Laptop”, 10.0, “Marker”, 3, 10, “Speakers”, “Camera”, 310.25]
#a.Create separate list of string and numbers,
#b.Sort the string list in ascending and descending order
#c.Sort the string list by length of elements in the list
#d.Sort the numbers list in ascending and descending order
Gadgets = ["Mobile", "Laptop", 10.0, "Marker", 3, 10, "Speakers", "Camera", 310.25]

strings = [x for x in Gadgets if type(x) == str]
numbers = [x for x in Gadgets if type(x) in [int, float]]

# Results
print("Strings:", strings)
print("Numbers:", numbers)

print("\nStrings Asc:", sorted(strings))
print("Strings Desc:", sorted(strings, reverse=True))
print("Strings by Length:", sorted(strings, key=len))

print("\nNumbers Asc:", sorted(numbers))
print("Numbers Desc:", sorted(numbers, reverse=True))
