number = []
for i in range(100):
    num = int(input())
    number.append(num)
max_num = None
for num in number:
    if max_num is None or num > max_num:
        max_num = num
num_pos = number.index(max_num)+1
print(max_num)
print(num_pos)
