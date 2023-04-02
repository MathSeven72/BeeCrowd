
sand = {"1": 4.00, "2": 4.50, "3": 5.00, "4": 2.00, "5": 1.50}

a, b = input().split()
b = float(b)
value = sand[a]* b

print('Total: R$ {:.2f}'.format(value))
