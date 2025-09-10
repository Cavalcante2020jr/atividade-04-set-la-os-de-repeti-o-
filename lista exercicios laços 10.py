# Função para gerar lista de números pares
def numeros_pares_entre(n1, n2):
    lista_pares = []
    # Garantir que o intervalo seja entre o menor e o maior número
    for num in range(min(n1, n2), max(n1, n2) + 1):
        if num % 2 == 0:
            lista_pares.append(num)
    return lista_pares

# Recebe os números inteiros
n1 = int(input("Digite o primeiro número inteiro: "))
n2 = int(input("Digite o segundo número inteiro: "))

# Gera e exibe a lista de números pares
pares = numeros_pares_entre(n1, n2)
print(f"Os números pares entre {n1} e {n2} são: {pares}")
