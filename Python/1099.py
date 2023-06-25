N = int(input())

for _ in range(N):
    X, Y = map(int, input().split())

    soma = 0
    if X > Y:
        discart = X
        X = Y
        Y = discart
    for num in range(X+1, Y):
        if num % 2 != 0:
            soma += num

    print(soma)
