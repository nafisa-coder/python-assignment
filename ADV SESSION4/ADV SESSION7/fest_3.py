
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


student = StudentPass("Nafisa")
alumni = AlumniPass("Mustafa")

print(student.group_price())
print(student.group_price(4))
print(student.group_price(4, 10))

print(alumni.group_price(2, 25))
