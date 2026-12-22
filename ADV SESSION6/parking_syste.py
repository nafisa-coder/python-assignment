
class Vehicle:
    def __init__(self, reg_no, owner, hours, rate):
        self.reg_no = reg_no
        self.owner = owner
        self.hours = hours
        self.rate = rate

    def parking_charge(self):
        return self.hours * self.rate


class TwoWheeler(Vehicle):
    def __init__(self, reg_no, owner, hours):
        super().__init__(reg_no, owner, hours, 10)


class FourWheeler(Vehicle):
    def __init__(self, reg_no, owner, hours):
        super().__init__(reg_no, owner, hours, 30)


car = FourWheeler("GJ01AB1234", "Mustafa", 3)
bike = TwoWheeler("GJ02CD5678", "Nafisa", 5)

print("Four Wheeler Charge:", car.parking_charge())
print("Two Wheeler Charge:", bike.parking_charge())
