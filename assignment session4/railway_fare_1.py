distance = float(input("Enter distance in km: "))
travel_class = input("Enter class (SL, 3A, 2A): ")

if travel_class == "SL":
  fare = distance * 0.80
  print("Fare: ₹" + str(fare))

elif travel_class == "3A":
  fare = distance * 2.10
  print("Fare: ₹" + str(fare))

elif travel_class == "2A":
  fare = distance * 3.00
  print("Fare: ₹" + str(fare))

else:
  print("Invalid travel class")