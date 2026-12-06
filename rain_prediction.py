humidity=int(input("Enter humidity percentage:"))

if humidity>=80:
    print("High chance of rain")
elif humidity>=50:
    print("Possibility of rain")
else:
    print("Low chance of rain")
