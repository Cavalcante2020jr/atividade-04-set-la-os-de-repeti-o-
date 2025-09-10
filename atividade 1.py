while True:
    try:
        nota = float(input("Digite uma nota entre 0 e 5: "))
        if 0 <= nota <= 5:
            print(f"Nota válida: {nota}")
            break
        else:
            print("Erro: a nota deve estar entre 0 e 5.")
    except ValueError:
        print("Erro: por favor, digite um número válido.")
