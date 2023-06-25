grenais = 0
vitorias_inter = 0
vitorias_gremio = 0
empates = 0

while True:
    gols_inter, gols_gremio = map(int, input().split())

    grenais += 1

    if gols_inter > gols_gremio:
        vitorias_inter += 1
    elif gols_gremio > gols_inter:
        vitorias_gremio += 1
    else:
        empates += 1

    resposta = int(input("Novo grenal (1-sim 2-nao)\n"))

    if resposta == 1:
        continue
    else:
        break

print(f"{grenais} grenais")
print(f"Inter:{vitorias_inter}")
print(f"Gremio:{vitorias_gremio}")
print(f"Empates:{empates}")

if vitorias_inter > vitorias_gremio:
    print("Inter venceu mais")
elif vitorias_gremio > vitorias_inter:
    print("Gremio venceu mais")
else:
    print("Nao houve vencedor")
