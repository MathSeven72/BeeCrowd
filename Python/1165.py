from math import isqrt

def main():
    cases = int(input())
    for _ in range(cases):
        n = int(input())
        if n == 2:
            print(f"{n} eh primo")
            continue
        elif n <= 1 or n % 2 == 0:
            print(f"{n} nao eh primo")
            continue
        for i in range(3, isqrt(n) + 1, 2):
            if n % i == 0:
                print(f"{n} nao eh primo")
                break
        else:
            print(f"{n} eh primo")

if __name__ == "__main__":
    main()
