s = 0.0
denominador = 1.0

for numerador in range(1, 40, 2):
    s += numerador / denominador
    denominador *= 2

print(f"{s:.2f}")
