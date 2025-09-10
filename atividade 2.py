# Validação do nome
while True:
    nome = input("Digite seu nome (mínimo 4 caracteres): ").strip()
    if len(nome) >= 4:
        break
    else:
        print("Erro: o nome deve ter pelo menos 4 caracteres.")

# Validação da idade
while True:
    idade_input = input("Digite sua idade (entre 1 e 100): ").strip()
    if idade_input.isdigit():
        idade = int(idade_input)
        if 1 <= idade <= 100:
            break
        else:
            print("Erro: a idade deve estar entre 1 e 100.")
    else:
        print("Erro: digite um número inteiro válido.")

# Validação do salário
while True:
    try:
        salario = float(input("Digite seu salário (valor positivo): ").strip())
        if salario > 0:
            break
        else:
            print("Erro: o salário deve ser um valor positivo.")
    except ValueError:
        print("Erro: digite um valor numérico válido.")

# Validação do gênero
while True:
    genero = input("Digite seu gênero (F - feminino, M - masculino, O - outro): ").strip().lower()
    if genero in ['f', 'm', 'o']:
        break
    else:
        print("Erro: gênero inválido. Use F, M ou O.")

# Validação da situação empregatícia
while True:
    situacao = input("Digite sua situação empregatícia (E - empregado, D - desempregado, A - autônomo): ").strip().lower()
    if situacao in ['e', 'd', 'a']:
        break
    else:
        print("Erro: situação inválida. Use E, D ou A.")

# Exibição dos dados
print("\n--- Dados do Formulário ---")
print(f"Nome: {nome}")
print(f"Idade: {idade}")
print(f"Salário: R${salario:.2f}")

genero_extenso = {'f': 'Feminino', 'm': 'Masculino', 'o': 'Outro'}
situacao_extenso = {'e': 'Empregado', 'd': 'Desempregado', 'a': 'Autônomo'}

print(f"Gênero: {genero_extenso[genero]}")
print(f"Situação Empregatícia: {situacao_extenso[situacao]}")
