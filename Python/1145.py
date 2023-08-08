X, Y = map(int, input().split())

count = 0
for i in range(1, Y + 1):
    print(i, end="")
    count += 1
    if count < X:
        print(" ", end="")
    else:
        print()
        count = 0

if count != 0:
    print()


'''Neste programa, primeiro lemos os valores de X e Y da entrada usando
input() e split(). Em seguida, usamos um loop for para percorrer de 1 até
Y, imprimindo cada número seguido de um espaço em branco. Após imprimir X
números, pulamos para a próxima linha utilizando print() sem argumentos. No
final, verificamos se a última linha ficou completa ou não e, se não,
imprimimos uma nova linha em branco.'''
