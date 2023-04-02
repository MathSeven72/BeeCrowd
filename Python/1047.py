inicioH, inicioM, fimH, fimM = map(int, input().split())
horas = 0
minutos = 0
if inicioH < fimH:
    horas = abs(inicioH - fimH)
    if inicioM < fimM:
        minutos = abs(inicioM - fimM)
    if inicioM > fimM:
        horas -= 1
        minutos = (60-inicioM)+fimM
    if inicioM == fimM:
        minutos = 0
if inicioH > fimH:
    horas = (fimH+24)-inicioH
    if inicioM < fimM:
        minutos = abs(inicioM - fimM)
    if inicioM > fimM:
        horas -= 1
        minutos = (60-inicioM)+fimM
    if inicioM == fimM:
        minutos = 0
if inicioH == fimH:
    if inicioM < fimM:
        minutos = abs(inicioM - fimM)
        horas = 0
    if inicioM > fimM:
        horas = 23
        minutos = (60-inicioM)+fimM
    if inicioM == fimM:
        horas = 24
        minutos = 0

print(f"O JOGO DUROU {horas} HORA(S) E {minutos} MINUTO(S)")
