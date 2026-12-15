# GERADOR DE TABUADA
while True:
    try:
        numero_base = int(input("Digite o número base da tabuada: "))
        limite_maximo = int(input("Digite o número limite máximo: "))

        if limite_maximo < 1:
            print("Erro: o limite deve ser maior ou igual a 1.")
            continue
        break

    except ValueError:
        print("Erro: digite apenas números inteiros.")

#GERAÇÃO DO RESULTADO
print(f"\nTABUADA DO {numero_base}")
print("=" * 12)

for contador in range(1, limite_maximo + 1):
    resultado = numero_base * contador
    print(f"{numero_base} x {contador} = {resultado}")

print("=" * 12)