# Inicializando as variáveis para contar os positivos, negativos e zeros
positivos = 0
negativos = 0
zeros = 0

# Laço para pedir 8 números inteiros
for i in range(8):
    numero = int(input(f"Digite o {i+1}º número inteiro: "))
    
    # Verificando se o número é positivo, negativo ou zero
    if numero > 0:
        positivos += 1
    elif numero < 0:
        negativos += 1
    else:
        zeros += 1

# Exibindo os resultados
print(f"\nQuantidade de números positivos: {positivos}")
print(f"Quantidade de números negativos: {negativos}")
print(f"Quantidade de zeros: {zeros}")
