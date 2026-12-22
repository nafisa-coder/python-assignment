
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


class ElectricCar(FourWheeler):
    def __init__(self, reg_no, owner, hours, battery_kwh):
        super().__init__(reg_no, owner, hours)
        self.battery_kwh = battery_kwh

    def charging_cost(self, units):
        return units * 12


ev = ElectricCar("GJ03EF1234", "Aarav", 2, 60)

print("Parking Charge:", ev.parking_charge())
print("Charging Cost:", ev.charging_cost(10))
