city=input("Enter your city name:")

temprature=float(input("Enter temprature in Celsius:"))

if temprature >= 35:
    print("Weather:Very Hot")
elif temprature>=25:
    print("Weather:Cool")
else:
    print("Weather:Cold")

print("City:",city)
print("Temprature:",temprature,"Degree Celsius")
