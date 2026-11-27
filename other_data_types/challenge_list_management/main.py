meat = ["Ham", 3.99, 50, "Sliced"]
cheese = ["Cheddar", 5.49, 100, "Sharp"]
condiment = ["Mustard", 1.99, 75, "Spicy"]

# deli department main list  , include lists meat, cheese and condiment 

deli_dept = [meat, cheese, condiment]
##print(deli_dept)
print("Initial Deli List:", deli_dept)

# check if ham is in list meat and its quantity is less than 
if "Ham" in meat and meat[2] < 100:
    # Update the quantity to 100
    meat[2] = 100

# Seasonal Meat list
seasonal_meat = ["Turkey", 4.50, 100, "Sliced"]

# Append seasonal_meat to deli_dept
deli_dept.append(seasonal_meat)

deli_dept.remove(condiment)

deli_dept.sort()

print("Updated Deli List:", deli_dept)

