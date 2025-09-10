# Função para calcular a soma dos números ímpares
def soma_impares_entre(n1, n2):
    soma = 0
    # Garantir que o intervalo seja entre o menor e o maior número
    for num in range(min(n1, n2), max(n1, n2) + 1):
        if num % 2 != 0:
            soma += num
    return soma

# Recebe os números inteiros
n1 = int(input("Digite o primeiro número inteiro: "))
n2 = int(input("Digite o segundo número inteiro: "))

# Calcula a soma dos números ímpares
soma = soma_impares_entre(n1, n2)
print(f"A soma dos números ímpares entre {n1} e {n2} é: {soma}")
