class circuit_measurement:

    # Constructor
    def __init__(self, voltage, current):
        self.voltage = voltage
        self.current = current

    # Method to estimate power
    def power_estimate(self):
        power = self.voltage * self.current
        return power

    # Method to estimate resistance
    def resistance_estimate(self):
        if self.current != 0:
            resistance = self.voltage / self.current
            return resistance
        else:
            return "Resistance cannot be calculated (current=0)."

# User program
V = float(input("Enter voltage(V): "))
I = float(input("Enter current(I): "))

obj = circuit_measurement(V, I)

print("Power =", obj.power_estimate(), "Watts")
print("Resistance =", obj.resistance_estimate(), "Ohms")
