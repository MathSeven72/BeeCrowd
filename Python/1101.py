while True:
    M, N = map(int, input().split())

    if M <= 0 or N <= 0:
        break

    if M > N:
        M, N = N, M

    soma = 0
    sequencia = ''

    for num in range(M, N+1):
        sequencia += str(num) + ' '
        soma += num

    sequencia = sequencia.strip()

    print(f"{sequencia} Sum={soma}")
