
class FestPass:
    def __init__(self, name):
        self.name = name

    def price(self):
        return 500

    def perks(self):
        return "General entry"

    def group_price(self, count=1, discount_percent=0):
        total = self.price() * count
        discount = total * discount_percent / 100
        return total - discount


class StudentPass(FestPass):
    def price(self):
        return 300

    def perks(self):
        return "Student entry and food coupon"


class AlumniPass(FestPass):
    def price(self):
        return 800

    def perks(self):
        return "Alumni entry and refreshment"


class VIPPass(FestPass):
    def price(self):
        return 2000

    def perks(self):
        return "VIP entry and special seating"


# Dictionary for pass types

pass_types = {
    "G": FestPass,
    "S": StudentPass,
    "A": AlumniPass,
    "V": VIPPass
}


registered_passes = []

while True:
    name = input("Enter holder name (or stop to finish): ")

    if name.lower() == "stop":
        break

    pass_type = input("Enter pass type (G/S/A/V): ").upper()

    if pass_type not in pass_types:
        print("Invalid pass type!")
        continue

    count = int(input("Enter number of passes: "))
    discount = float(input("Enter discount percentage: "))

    obj = pass_types[pass_type](name)

    amount = obj.group_price(count, discount)

    registered_passes.append([obj, count, discount, amount])

    print("Registration successful!")
    print("Amount: ₹", amount)


# Day-end report

type_totals = {
    "G": 0,
    "S": 0,
    "A": 0,
    "V": 0
}

grand_total = 0

print("\n===== FEST REGISTRATION REPORT =====")

for record in registered_passes:
    obj = record[0]
    count = record[1]
    discount = record[2]
    amount = record[3]

    print("Holder:", obj.name)
    print("Passes:", count)
    print("Amount: ₹", amount)
    print("------------------------")

    # Identify type using dictionary
    for key in pass_types:
        if type(obj) == pass_types[key]:
            type_totals[key] += amount

    grand_total += amount


print("\n===== PER TYPE TOTAL =====")

for key in type_totals:
    print(key, ": ₹", type_totals[key])

print("Grand Total: ₹", grand_total)
