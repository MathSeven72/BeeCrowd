
def dimensions(A):
    line = len(A)
    columns = len(A[0])
    # matrix = len(A[0][0])
    return line, columns
    #################################

# ENTRADAS


# numero de cenarios == nDc
print('indique a quantidade casos')
nDc = int(input())
# pode conter até 1M de cenarios teste
# cenarios a serem analizados == cAsA
cAsA = []
# numero total de renas == nTr
# numero utilizado de renas == nUr
for i in range(nDc):
    temp = []
    print('indique o total de renas seguido pelo numero de renas utilizadas cenario =>', i+1)
    nTr, nUt = input().split()
    nTr = int(nTr)
    temp.append(nTr)
    # numero total de renas 0 ate 10k
    nUt = int(nUt)
    temp.append(nUt)
    # numero de renas utilizadas 0 ate 10k
    cAsA.append(temp)
print(cAsA)
# nome e informacoes das renas totais == nEiFt
nEiFt = []
# nomes podem ter ate 100 char
# peso podem ter ate 300 int
# idade podem ter ate 300 int
# altura podem ter ate 3.00 float
# for z in range(len(cAsA)):
for x in range(nDc):
    print('informe os nomes das renas para cenario =>',x+1)
    nTr = 0
    # nome e informacoes das renas por caso == nEiDrPc
    nEiDrPc = []
    nTr = cAsA[x][0]
    nEiFt.append(nEiDrPc)
    nEiDrPc.clear()
    for y in range(nTr):
        renas_infos = input()
        nEiDrPc.append(renas_infos.split())
        linha, coluna = dimensions(nEiDrPc)
# conversão de string para suas respectivas naturezas
    for x in range(linha):
        for y in range(coluna):
            if y > 0 and y < 3:
                nEiDrPc[x][y] = int(nEiDrPc[x][y])
            elif y == 3:
                nEiDrPc[x][y] = float(nEiDrPc[x][y])
            else:
                continue



# linha, coluna, matrix = dimensions(nEiFt)


# ordenar segunda a seguinte forma
# 1º peso == decrescente,
# 2º idade == ascendente,
# 3º altura,
# 4º nome
print(nEiFt)
for i in range(len(nEiFt)):
    print(nEiFt[i])



10111001
01110100

00101110