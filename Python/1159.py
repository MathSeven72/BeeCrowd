while True:
    soma = 0
    x = int(input())
    if x == 0:
        break
    for i in range(10):
        if x % 2 == 0:
            soma += x
            x += 1
        else:
            x += 1
    print(soma)
    soma = 0
