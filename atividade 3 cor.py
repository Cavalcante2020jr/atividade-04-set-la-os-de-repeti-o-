import string

# Conjunto de caracteres especiais
caracteres_invalidos = set(string.punctuation + " ")

while True:
    usuario = input("Digite o nome de usuário: ").strip()
    senha = input("Digite a senha: ").strip()

    # Verifica se há caracteres especiais ou espaços
    if any(char in caracteres_invalidos for char in usuario):
        print("Erro: o nome de usuário não pode conter espaços ou caracteres especiais.\n")
        continue

    if any(char in caracteres_invalidos for char in senha):
        print("Erro: a senha não pode conter espaços ou caracteres especiais.\n")
        continue

    # Regras de senha vs nome de usuário
    if senha == usuario:
        print("Erro: a senha não pode ser igual ao nome de usuário.\n")
    elif usuario.lower() in senha.lower():
        print("Erro: a senha não pode conter o nome de usuário.\n")
    else:
        print("Usuário e senha cadastrados com sucesso!")
        break
