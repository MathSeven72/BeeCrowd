X = int(input())  # Lê o valor de X
Z = int(input())  # Lê o valor de Z

while Z <= X:  # Enquanto Z for menor ou igual a X, lê um novo valor para Z
    Z = int(input())

soma = 0  # Variável para armazenar a soma dos valores
contagem = 0  # Variável para contar quantos valores foram somados

while soma <= Z:
    # Enquanto a soma for menor ou igual a Z, adiciona um novo valor à soma
    soma += X
    X += 1
    contagem += 1

print(contagem)  # Imprime a contagem de valores somados
