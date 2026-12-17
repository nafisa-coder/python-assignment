fee = 1200
rate = 5.5
gym_name = "FitZone"
is_open = True
workouts = ["Running", "Cycling", "Yoga"]

trainer = {
    "name": "Rahul",
    "age": 30
}

print("Fee:", type(fee))
print("Rate:", type(rate))
print("Gym Name:", type(gym_name))
print("Open:", type(is_open))
print("Workouts:", type(workouts))
print("Trainer:", type(trainer))

fee_copy = fee

print("ID of fee:", id(fee))
print("ID of fee_copy:", id(fee_copy))

fee_copy = 2000

print("After changing fee_copy:")

print("ID of fee:", id(fee))
print("ID of fee_copy:", id(fee_copy))