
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


class ValetService:
    def valet_fee(self):
        return 50


class ValetElectricCar(ElectricCar, ValetService):
    def __init__(self, reg_no, owner, hours, battery_kwh):
        ElectricCar.__init__(self, reg_no, owner, hours, battery_kwh)

    def bill(self, units):
        return (self.parking_charge() +
                self.charging_cost(units) +
                self.valet_fee())


valet_car = ValetElectricCar("GJ04GH1234", "Nafisa", 2, 60)

print("Total Bill:", valet_car.bill(10))
