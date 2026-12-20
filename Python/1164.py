from math import isqrt

def main():
    cases = int(input())
    for _ in range(cases):
        perfect = int(input())
        if perfect <= 1:
            print(f"{perfect} nao eh perfeito")
            continue

        divisors = 0
        for n in range(1, isqrt(perfect) + 1):
            if perfect % n == 0:
                divisors += n
                if n != perfect // n and n != 1:
                    divisors += perfect // n
        if divisors == perfect:
            print(f"{perfect} eh perfeito")
        else:
            print(f"{perfect} nao eh perfeito")


if __name__ == "__main__":
    main()
