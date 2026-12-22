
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


members = []

while True:

    print("\n===== GYM MANAGEMENT =====")
    print("1. Add member")
    print("2. Show all")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        name = input("Enter name: ")
        plan = input("Enter plan: ")

        if plan not in ["Basic", "Standard", "Premium"]:
            print("Invalid plan!")
            continue

        months = int(input("Enter months (1-12): "))

        if months < 1 or months > 12:
            print("Invalid months!")
            continue

        member = Member(name, plan, months)

        members.append(member)

        print("Member added successfully!")

    elif choice == "2":

        total_revenue = 0

        for member in members:
            print("\nName:", member.name)
            print("Plan:", member.plan)
            print("Months:", member.months)
            print("Total Fee: ₹", member.total_fee())

            total_revenue += member.total_fee()

        print("\nTotal Revenue: ₹", total_revenue)

    elif choice == "3":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")
