import math

A, B, C = map(float, input().split())

D = B**2 - 4*A*C

x1 = (-B + math.sqrt(D)) / (2*A)
x2 = (-B - math.sqrt(D)) / (2*A)

print(f"{x1:.4f} {x2:.4f}")