x = int(input())
y = int(input())

# Verifica se X é maior que Y e troca os valores, se necessário
if x > y:
    x, y = y, x

# Percorre todos os números entre X e Y, incluindo ambos
for num in range(x+1, y):
    if num % 5 == 2 or num % 5 == 3:
        print(num)
