def main():
    n = []

    for _ in range(20):
        n.append(int(input()))

    esq, dir = 0, 19

    while esq < dir:
        n[esq], n[dir] = n[dir], n[esq]
        esq += 1
        dir -= 1

    for x in range(20):
        print(f"N[{x}] = {n[x]}")

if __name__ == "__main__":
    main()
