
P = float(input("Enter Principal: "))
R = float(input("Enter Rate of Interest: "))
T = float(input("Enter Time in years: "))
SI = (P * R * T) / 100
print("Simple Interest:", SI)
CI = P * (pow((1 + R / 100), T))
print("Compound Interest:", CI)
