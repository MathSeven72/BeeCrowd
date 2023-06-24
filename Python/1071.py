# Lê os valores de entrada
X = int(input())
Y = int(input())

# Inicializa a soma como zero
soma = 0

# Verifica se X é maior que Y e inverte os valores se necessário
if X > Y:
    X, Y = Y, X

# Percorre os números entre X e Y (inclusive)
for num in range(X + 1, Y):
    # Verifica se o número é ímpar
    if num % 2 != 0:
        # Incrementa a soma com o número ímpar
        soma += num

# Imprime a soma dos números ímpares
print(soma)
