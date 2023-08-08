N = int(input())

for _ in range(N):
    X, Y = map(int, input().split())
    soma = 0
    count = 0
    while count < Y:
        if X % 2 != 0:
            soma += X
            count += 1
        X += 1
    print(soma)
