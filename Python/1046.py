inicio, fim = map(int,input().split())
if inicio == fim:
    print("O JOGO DUROU 24 HORA(S)")
elif inicio < fim and inicio < 12:
    tempo = abs(inicio - fim)
    print(f"O JOGO DUROU {tempo} HORA(S)")
elif inicio < fim and inicio > 12:
    tempo = abs(inicio - fim)
    print(f"O JOGO DUROU {tempo} HORA(S)")
elif inicio > fim:
    tempo = (fim+24)-inicio
    print(f"O JOGO DUROU {tempo} HORA(S)")
