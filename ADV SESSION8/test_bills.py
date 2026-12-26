from hardware_shop.bill_numbers import new_bill_number

numbers = []

for i in range(20):
    number = new_bill_number()
    print(number)
    numbers.append(number)

duplicates = len(numbers) - len(set(numbers))

if duplicates == 0:
    print("Duplicates: 0")
else:
    print("Duplicates:", duplicates)