N = int(input())  # Lê o valor de N

fibonacci = [0, 1]
# Inicializa a lista com os primeiros dois números da sequência

# Gera os próximos números da sequência até atingir N
for i in range(2, N):
    fibonacci.append(fibonacci[i-1] + fibonacci[i-2])

# Imprime os N primeiros números da sequência
for num in range(len(fibonacci)-1):
    print(fibonacci[num], end=" ")

print(fibonacci[len(fibonacci)-1])
