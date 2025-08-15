import math

P = float(input("Enter Initial Principal amount (P): "))
r = float(input("Enter Annual Interest rate (r): "))
n = int(input("Enter Interest Coumpound rate (n): "))
t = int(input("Enter Number of Years (t): "))

A = P*(1 + r/n)**(n*t)
print (f"\nAfter {t} years, the investment will grow to be approximately ${A:.2f}")  