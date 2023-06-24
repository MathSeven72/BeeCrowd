lista = list()
positivos = 0
for i in range(6):
    ent = float(input())
    if ent > 0:
        lista.append(ent)
        positivos += 1

media = 0.0

for i in lista:
    media += i
media = media/positivos

print("{} valores positivos\n{:.1f}".format(positivos, media))
