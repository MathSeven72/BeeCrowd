pares = 0
for i in range(5):
    j = int(input())
    if j % 2 == 0:
        pares += 1
    else:
        continue

print("{} valores pares".format(pares))
