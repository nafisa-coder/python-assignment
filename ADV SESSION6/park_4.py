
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


# Day-end report

vehicles = [
    TwoWheeler("GJ01AB1111", "Amit", 5),
    TwoWheeler("GJ02CD2222", "Riya", 3),
    FourWheeler("GJ03EF3333", "Mustafa", 2),
    FourWheeler("GJ04GH4444", "Nafisa", 4),
    ElectricCar("GJ05IJ5555", "Aarav", 2, 60),
    ElectricCar("GJ06KL6666", "Meera", 3, 70),
    ValetElectricCar("GJ07MN7777", "Kabir", 2, 60),
    ValetElectricCar("GJ08OP8888", "Sara", 4, 80)
]

total_revenue = 0

print("===== PARKING DAY-END REPORT =====")

for vehicle in vehicles:
    print("Class:", type(vehicle).__name__)
    print("Registration:", vehicle.reg_no)
    print("Parking Charge: ₹", vehicle.parking_charge())
    print("----------------------------")

    total_revenue += vehicle.parking_charge()

print("Total Parking Revenue: ₹", total_revenue)
