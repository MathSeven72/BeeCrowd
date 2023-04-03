print('entre com um numero maior que 1:')
numero = int(input())
print('como quer que seja solucionado?\ncom metodo de gauss ou laço')
solucao = input()
if solucao == 'gauss':
    metade = numero/2
    gauss = (numero+1)*metade
    gauss = int(gauss)
    print('gauss ->', gauss)
elif solucao == 'laço':
    soma = 0
    contador = 1
    while contador <= numero:
        soma += contador
        contador += 1
    print('laço ->', soma)
