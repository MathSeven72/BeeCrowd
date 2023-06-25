# Lê o valor inteiro N
N = int(input())

# Inicializa as variáveis de contagem
dentro = 0
fora = 0

# Realiza N casos de teste
for _ in range(N):
    # Lê o valor inteiro X
    X = int(input())

    # Verifica se o valor está dentro do intervalo [10, 20]
    if 10 <= X <= 20:
        dentro += 1
    else:
        fora += 1

# Imprime o resultado
print(f"{dentro} in")
print(f"{fora} out")
