def fibonacci_count(a, b):
    fib_nums = [1, 2]
    count = 0

    # Gerar números de Fibonacci até b
    while fib_nums[-1] <= b:
        next_num = fib_nums[-1] + fib_nums[-2]
        fib_nums.append(next_num)

    # Contar números de Fibonacci no intervalo [a, b]
    for num in fib_nums:
        if a <= num <= b:
            count += 1

    return count


# Entrada de casos de teste
while True:
    a, b = map(int, input().split())

    if a == 0 and b == 0:
        break

    # Chamar a função para contar os números de Fibonacci
    result = fibonacci_count(a, b)

    # Imprimir o resultado
    print(result)
