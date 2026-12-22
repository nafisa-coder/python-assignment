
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

    def total_fee(self):
        return self.fee * self.months

    def renew(self, extra_months):
        self.months += extra_months


member = Member("Aarav", "Standard", 3)

print("Original Total: ₹", member.total_fee())

member.renew(2)

print("New Total: ₹", member.total_fee())
