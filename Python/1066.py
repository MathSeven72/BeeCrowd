pares = 0
impares = 0
positivos = 0
negativos = 0
for i in range(5):
    j = int(input())
    if j % 2 == 0:
        pares += 1
        if j > 0:
            positivos += 1
        elif j < 0:
            negativos += 1
        else:
            continue
    elif j % 2 != 0:
        impares += 1
        if j > 0:
            positivos += 1
        elif j < 0:
            negativos += 1
        else:
            continue
    else:
        continue

print("{} valor(es) par(es)\n{} valor(es) impar(es)"
      .format(pares, impares))
print("{} valor(es) positivo(s)\n{} valor(es) negativo(s)"
      .format(positivos, negativos))
