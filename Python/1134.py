abastecimentos = [0, 0, 0]  # Inicializa a lista de abastecimentos com zeros

while True:
    codigo = int(input())  # Lê o código de combustível abastecido

    if codigo == 4:  # Verifica se o código é igual a 4 (Fim)
        break  # Encerra o loop e sai do programa

    if 1 <= codigo <= 3:  # Verifica se o código é válido
        abastecimentos[codigo - 1] += 1
        # Incrementa a contagem do combustível correspondente
    else:
        continue  # Solicita um novo código se o código atual for inválido

# Imprime a mensagem de agradecimento
print("MUITO OBRIGADO")
# Imprime a quantidade de clientes que abasteceram cada tipo de combustível
print("Alcool:", abastecimentos[0])
print("Gasolina:", abastecimentos[1])
print("Diesel:", abastecimentos[2])
