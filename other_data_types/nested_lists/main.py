vegetables = ["tomatoes", "potatoes", "onions"]

#remove onions
vegetables.remove("onions")

print(vegetables)

#Add items to vegetables list

if "carrots" not in vegetables:
    vegetables.append("carrots")

else: 
    print("carrots are already in the list.")

if "cucumbers" not in vegetables:
    vegetables.append("cucumbers")

else:
    print("cucumbers are already in the list.")

vegetables.sort()


print("Updated Vegetable Inventory:" , vegetables)
