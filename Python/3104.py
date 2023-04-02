inicioH, inicioM, fimH, fimM = map(int, input().split())
horas = fimH-inicioH
minutos = fimM-inicioM
if inicioH == fimH and inicioM == fimM:
    print("O JOGO DUROU 24 HORA(S) E 0 MINUTO(S)")
if horas < 0:
    horas = 24+(fimH-inicioH)
if minutos < 60:
    minutos = 60+(fimM-inicioM):
print(f"O JOGO DUROU {horas} HORA(S) E {minutos} MINUTO(S)")