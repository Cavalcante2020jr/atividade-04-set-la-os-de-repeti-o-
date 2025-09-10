# Função para verificar se o número é primo
def verificar_primo(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):  # Checa até a raiz quadrada do número
        if num % i == 0:
            return False
    return True

# Solicita o número inteiro ao usuário
numero = int(input("Digite um número inteiro: "))

# Verifica e exibe se o número é primo ou não
if verificar_primo(numero):
    print(f"{numero} é um número primo.")
else:
    print(f"{numero} não é um número primo.")
