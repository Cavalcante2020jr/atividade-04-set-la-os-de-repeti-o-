# Função para verificar se o número é perfeito
def verificar_numero_perfeito(num):
    soma_divisores = 0

    # Encontrar os divisores do número (excluindo ele mesmo)
    for i in range(1, num):
        if num % i == 0:
            soma_divisores += i
    
    # Verificar se a soma dos divisores é igual ao número
    return soma_divisores == num

# Solicita o número inteiro ao usuário
numero = int(input("Digite um número inteiro: "))

# Verifica e exibe se o número é perfeito ou não
if verificar_numero_perfeito(numero):
    print(f"{numero} é um número perfeito.")
else:
    print(f"{numero} não é um número perfeito.")
