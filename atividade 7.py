# Inicializa a variável com um valor alto
menor = None

print("Digite 7 números inteiros:")

for i in range(1, 8):
    num = int(input(f"Digite o {i}º número: "))
    
    # Na primeira iteração, define o primeiro número como o menor
    if menor is None or num < menor:
        menor = num

print(f"\nO menor número digitado foi: {menor}")
