N = int(input())

total_cobaias = 0
total_ratos = 0
total_sapos = 0
total_coelhos = 0

for _ in range(N):
    quantia, tipo = input().split()
    quantia = int(quantia)

    total_cobaias += quantia

    if tipo == 'C':
        total_coelhos += quantia
    elif tipo == 'R':
        total_ratos += quantia
    elif tipo == 'S':
        total_sapos += quantia

percentual_ratos = (total_ratos / total_cobaias) * 100
percentual_sapos = (total_sapos / total_cobaias) * 100
percentual_coelhos = (total_coelhos / total_cobaias) * 100

print("Total: {} cobaias".format(total_cobaias))
print("Total de coelhos: {}".format(total_coelhos))
print("Total de ratos: {}".format(total_ratos))
print("Total de sapos: {}".format(total_sapos))
print("Percentual de coelhos: {:.2f} %".format(percentual_coelhos))
print("Percentual de ratos: {:.2f} %".format(percentual_ratos))
print("Percentual de sapos: {:.2f} %".format(percentual_sapos))
