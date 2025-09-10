while True:
    try:
        print("\n=== Comparação de Crescimento Populacional ===")
        pop_a = input("Digite a população inicial da cidade A (ou -1 para sair): ").strip()

        if pop_a == "-1":
            print("Encerrando o programa.")
            break

        pop_a = int(pop_a)
        pop_b = int(input("Digite a população inicial da cidade B: "))
        taxa_a = float(input("Digite a taxa de crescimento anual da cidade A (em %): "))
        taxa_b = float(input("Digite a taxa de crescimento anual da cidade B (em %): "))

        # Validação
        if pop_a <= 0 or pop_b <= 0 or taxa_a <= 0 or taxa_b <= 0:
            print("Erro: Todos os valores devem ser positivos.\n")
            continue

        # Converte porcentagem para decimal
        taxa_a /= 100
        taxa_b /= 100

        # Se taxas iguais e populações diferentes -> nunca ultrapassa
        if taxa_a == taxa_b and pop_a != pop_b:
            print("\nCom as mesmas taxas de crescimento, uma cidade nunca ultrapassará a outra.")
            continue

        anos = 0
        a = pop_a
        b = pop_b

        # Verifica se é possível A ultrapassar B
        if a < b and taxa_a <= taxa_b:
            print("\nA cidade A nunca ultrapassará a cidade B com essas taxas.")
            continue

        # Verifica se é possível B ultrapassar A
        if b < a and taxa_b <= taxa_a:
            print("\nA cidade B nunca ultrapassará a cidade A com essas taxas.")
            continue

        # Cálculo do crescimento até ultrapassagem
        while a != b:
            a += a * taxa_a
            b += b * taxa_b
            anos += 1

            if a >= b:
                vencedor = "A"
                break
            elif b >= a:
                vencedor = "B"
                break

        print(f"\nResultado:")
        print(f"A cidade {vencedor} ultrapassará a cidade {'B' if vencedor == 'A' else 'A'} em {anos} anos.")
        print(f"População final da cidade A: {int(a)}")
        print(f"População final da cidade B: {int(b)}")

    except ValueError:
