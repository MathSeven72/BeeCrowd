num = [float(i) for i in (input().split())]
num.sort(reverse=True)
a = num[0]
b = num[1]
c = num[2]
if a >= (b+c):
    print('NAO FORMA TRIANGULO')
elif (a**2) == (b**2)+(c**2):
    print('TRIANGULO RETANGULO')
elif (a**2) > (b**2) + (c**2):
    print('TRIANGULO OBTUSANGULO')
elif (a**2) < (b**2)+(c**2):
    print('TRIANGULO ACUTANGULO')

if a == b == c:
    print('TRIANGULO EQUILATERO')

if a == b != c or b == c != a or a == c != b:
    print('TRIANGULO ISOSCELES')
