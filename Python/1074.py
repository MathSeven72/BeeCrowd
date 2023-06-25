num_x = int(input())
for i in range(num_x):
    y = int(input())
    if y > 0:
        if y % 2 == 0:
            print("EVEN POSITIVE")
        elif y % 2 != 0:
            print("ODD POSITIVE")
    elif y < 0:
        if y % 2 == 0:
            print("EVEN NEGATIVE")
        elif y % 2 != 0:
            print("ODD NEGATIVE")
    else:
        print("NULL")
