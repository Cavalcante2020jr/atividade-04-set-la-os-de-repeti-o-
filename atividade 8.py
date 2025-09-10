produto = 1
soma = 0

print("Digite 6 números:")

for i in range(1, 7):
    num = float(input(f"Digite o {i}º número: "))
    produto *= num
    soma += num

media = soma / 6

print(f"\nProduto dos números: {produto}")
print(f"Média aritmética: {media}")
