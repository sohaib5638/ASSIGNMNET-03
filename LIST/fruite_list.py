#Create a list [“apple”, “raspberry”, “pineapple”, “cherry”]. 
#a.How can you check if apple is present in the list and get the index of the element (if present)
#b.Now replace the raspberry and pineapple with orange.
#c.Insert “apricot” at index 2.
#d.Extend the resulting list with items “car”, “bike”, “aeroplane”.
fruit = ["apple", "raspberry", "pineapple", "cherry"]

if "apple" in fruit:
         print(fruit.index("apple"))
else:
    print("Not Found")

fruit[1:3] = ["orange"]
fruit.insert(1, "apricot")
fruit.extend(["car" , "bike" , "aeroplane"])

print(fruit)
