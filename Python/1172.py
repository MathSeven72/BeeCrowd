def main():
    for i in range(10):
        vetor = int(input())
        if vetor <= 0:
            vetor = 1
        print(f"X[{i}] = {vetor}")


if __name__ == "__main__":
    main()