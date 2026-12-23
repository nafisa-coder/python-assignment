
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


p1 = FestPass("Amit")
p2 = StudentPass("Riya")
p3 = AlumniPass("Mustafa")
p4 = VIPPass("Nafisa")

passes = [p1, p2, p3, p4]

for p in passes:
    print("Holder:", p.name)
    print("Price: ₹", p.price())
    print("Perks:", p.perks())
    print("----------------")
