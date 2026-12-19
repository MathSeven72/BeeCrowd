def main():
    cases = int(input())
    for i in range(cases):
        entre = input().split()
        Pa = int(entre[0])
        Pb = int(entre[1])
        G1 = float(entre[2])
        G2 = float(entre[3])

        count = 0
        while Pa <= Pb:
            Pa += int((Pa * G1) / 100)
            Pb += int((Pb * G2) / 100)
            count += 1
            if count > 100:
                break

        if count > 100:
            print("Mais de 1 seculo.")
        else:
            print(f"{count} anos.")

main()

 