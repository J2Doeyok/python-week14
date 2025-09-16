from Array import CustomList

fruits = CustomList(["apple", "banana", "cherry"])
print("Original list:", fruits)

# To Append
fruits.append("mango")
print("After append 'mango':", fruits)

# To Insert
fruits.insert(1, "orange")
print("After insert 'orange' at index 1:", fruits)

# To Pop
popped = fruits.pop(2)
print("After pop at index 2:", fruits, "| Popped:", popped)

# To Remove
fruits.remove("orange")
print("After remove 'orange':", fruits)
