#Create a list [32,54,66,11,77,10,90]
#a.Remove items from the list with values less than 20.
#b.Sort the list in ascending and descending order.
#c.Now, compute the average value of the list items.
nums = [32, 54, 66, 11, 77, 10, 90]

nums = [n for n in nums if n >= 20]   
print("Ascending:", sorted(nums))
print("Descending:", sorted(nums, reverse=True))
print("Average:", sum(nums)/len(nums))
