def divisao_longa(A, B):
    resto = 0
    for i in range(len(A)):
        resto = (resto * 10 + int(A[i])) % B
    return resto


A = input()
B = int(input())

resto = divisao_longa(A, B)

print(resto)
