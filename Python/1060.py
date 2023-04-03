numbers = []
for j in range(6):
    number = float(input())
    numbers.append(number)
count = 0
for i in numbers:
    if i > 0:
        count += 1
print(f'{count} valores positivos')
