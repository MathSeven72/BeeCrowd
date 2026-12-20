def main():

    fibonacci = [0] * 61
    fibonacci[1] = 1

    for i in range(2, 61):
        fibonacci[i] = fibonacci[i - 1] + fibonacci[i - 2]
    n = int(input())
    for _ in range(n):
        index = int(input())
        print(f"Fib({index}) = {fibonacci[index]}")

if __name__ == "__main__":
    main()
