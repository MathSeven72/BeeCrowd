salario = input()
salario = float(salario)
reajuste = 0
if salario >= 0.00 and salario <= 400.00:
    reajuste = salario*0.15
    salario = salario+(salario*0.15)
    percentual = 15
elif salario >= 400.01 and salario <= 800.00:
    reajuste = salario*0.12
    salario = salario+(salario*0.12)
    percentual = 12
elif salario >= 800.01 and salario <= 1200.00:
    reajuste = salario*0.10
    salario = salario+(salario*0.10)
    percentual = 10
elif salario >= 1200.01 and salario <= 2000.00:
    reajuste = salario*0.07
    salario = salario+(salario*0.07)
    percentual = 7
elif salario > 2000.00:
    reajuste = salario*0.04
    salario = salario+(salario*0.04)
    percentual = 4
print(f'Novo salario: {salario:.2f}\nReajuste ganho: {reajuste:.2f}\nEm percentual: {percentual} %')
