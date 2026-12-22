
class Member:

    def __init__(self, name, plan, months):
        self.name = name
        self.plan = plan
        self.months = months

        fees = {
            "Basic": 800,
            "Standard": 1200,
            "Premium": 1800
        }

        self.fee = fees[plan]


m1 = Member("Aarav", "Basic", 3)
m2 = Member("Meera", "Standard", 2)
m3 = Member("Riya", "Premium", 4)
m4 = Member("Karan", "Basic", 6)
m5 = Member("Sana", "Standard", 5)

members = [m1, m2, m3, m4, m5]

for member in members:
    print("Name:", member.name)
    print("Plan:", member.plan)
    print("Monthly Fee: ₹", member.fee)
    print("-------------------")
