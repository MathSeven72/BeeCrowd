valores = list(map(int, input().split()))
A = valores[0]
tamanho = len(valores)
conta = 1
soma = 0
for _ in range(tamanho-1):
    N = valores[conta]
    if N <= 0:
        conta += 1
        continue
    else:
        for i in range(0, N):
            soma += A + i
            conta += 1

print(soma)

'''Neste algoritmo, primeiro lemos os valores de A e N em uma única linha,
usando a função map para converter os valores para inteiros. Em seguida,
iniciamos um loop while para garantir que o valor de N seja positivo. Se N
for negativo ou zero, partimos para um novo valor para N.

Depois disso, declaramos a variável soma e usamos um loop for para iterar
de 0 a N. Em cada iteração, somamos A + i à variável soma.

Finalmente, imprimimos o valor da soma.'''
