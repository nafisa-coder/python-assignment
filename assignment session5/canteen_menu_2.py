
prices = [45, 80, 60, 110, 20, 75, 50, 90]

total = 0
costly_count = 0

for price in prices:
    total = total + price

    if price > 60:
        costly_count = costly_count + 1

print("Total price: ₹" + str(total))
print("Dishes costing more than ₹60: " + str(costly_count))
