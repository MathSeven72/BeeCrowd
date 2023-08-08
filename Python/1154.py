soma = 0
qtd = 0
while True:
    age = int(input())
    if age < 0:
        break
    else:
        soma += age
        qtd += 1

print(f"{soma/qtd:.2f}")
