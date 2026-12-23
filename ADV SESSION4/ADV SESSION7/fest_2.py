
class FestPass:
    def __init__(self, name):
        self.name = name

    def price(self):
        return 500

    def perks(self):
        return "General entry"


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


def print_receipt(pass_obj):
    print("Holder:", pass_obj.name)
    print("Price: ₹", pass_obj.price())
    print("Perks:", pass_obj.perks())
    print("----------------")


passes = [
    StudentPass("Amit"),
    StudentPass("Riya"),
    StudentPass("Mustafa"),
    AlumniPass("Neha"),
    AlumniPass("Arjun"),
    VIPPass("Sara"),
    FestPass("Karan"),
    FestPass("Meera")
]

total = 0

for p in passes:
    print_receipt(p)
    total += p.price()

print("Total Amount: ₹", total)
