N = int(input())  # Lê o valor de N

fatorial = 1

# Calcula o fatorial de N
for i in range(1, N+1):
    fatorial *= i

print(fatorial)  # Imprime o resultado do fatorial
