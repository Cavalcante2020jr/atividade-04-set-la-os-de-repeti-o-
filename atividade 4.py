# Populações iniciais
pop_a = 90000
pop_b = 250000

# Taxas de crescimento
taxa_a = 0.035
taxa_b = 0.012

# Contador de anos
anos = 0

# Loop até a população de A ultrapassar ou igualar a de B
while pop_a < pop_b:
    pop_a += pop_a * taxa_a
    pop_b += pop_b * taxa_b
    anos += 1

# Resultado
print(f"A população da cidade A irá ultrapassar ou igualar a da cidade B em {anos} anos.")
print(f"População final da cidade A: {int(pop_a)}")
print(f"População final da cidade B: {int(pop_b)}")
