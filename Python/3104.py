import sys

sys.set_int_max_str_digits(0)

a = int(input())
b = int(input())
if a % 2 != 0:
    a = a / 3
    b = b / 3
elif a % 2 == 0:
    a = a / 2
    b = b / 2
resto = a % b
print(resto)
