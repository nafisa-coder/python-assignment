customer = input("Enter customer name: ")
item = input("Enter item name: ")
quantity = int(input("Enter quantity: "))
price = float(input("Enter price per unit: "))

amount = quantity * price
gst = amount * 5 / 100
total = amount + gst

print("\n\t\t\"Nafisa Kirana Store\"")
print("\nCustomer:\t" + customer)
print("Item:\t\t" + item)
print("Quantity:\t" + str(quantity))

print("\nAmount:\t\t₹" + str(amount))
print("GST (5%):\t₹" + str(gst))
print("Final Total:\t₹" + str(total))
print("Whole Rupees:\t₹" + str(int(total)))


# TEST BILL 1
# Customer: Ayesha
# Item: Rice
# Quantity: 4
# Price: 45.50
# Amount: ₹182.0
# GST (5%): ₹9.1
# Final Total: ₹191.1
# Whole Rupees: ₹191

# TEST BILL 2
# Customer: Ayesha
# Item: Rice
# Quantity: 2
# Price: 150
# Amount: ₹300.0
# GST (5%): ₹15.0
# Final Total: ₹315.0
# Whole Rupees: ₹315