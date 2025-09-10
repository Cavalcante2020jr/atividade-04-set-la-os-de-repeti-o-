# Função para gerar a tabuada
def gerar_tabuada(numero, inicio, fim):
    for i in range(inicio, fim + 1):
        print(f"{numero} x {i} = {numero * i}")

# Recebe os dados do usuário
numero = int(input("Digite o número para a tabuada: "))
inicio = int(input("Digite o início da tabuada: "))
fim = int(input("Digite o fim da tabuada: "))

# Gera a tabuada
gerar_tabuada(numero, inicio, fim)
