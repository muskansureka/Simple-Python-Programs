
import math
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
hcf = math.gcd(a, math.gcd(b, c))
print("HCF is:", hcf)
