x = int(input())
y = int(input())

# Verifica se X é maior que Y e troca os valores, se necessário
if x > y:
    x, y = y, x

soma = 0

# Percorre todos os números entre X e Y, incluindo ambos
for num in range(x, y+1):
    if num % 13 != 0:
        soma += num

print(soma)
