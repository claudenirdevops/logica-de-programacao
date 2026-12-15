# Identificar o salário bruto do colaborador
while True:
    try:
        sal_bruto = float(input("Informe o salário bruto do funcionário: R$ "))

        if sal_bruto < 0:
            print("O salário bruto não pode ser negativo. Tente novamente.")
            continue

        break

    except ValueError:
        print("Entrada inválida. Informe um valor numérico válido.")

# Calcular o desconto do INSS
if sal_bruto <= 1500.00:
    inss = sal_bruto * 0.08
elif sal_bruto > 3000.00:
    inss = sal_bruto * 0.12
else:
    inss = sal_bruto * 0.10

# Calcular o salário líquido
sal_liquido = sal_bruto - inss

# Exibir os resultados em formato resumido e formatado com duas casas decimais
print("\nRESUMO:")
print(f"Salário bruto......: R$ {sal_bruto:>10,.2f}")
print(f"Desconto do INSS...: R$ {inss:>10,.2f}")
print(f"Salário líquido....: R$ {sal_liquido:>10,.2f}\n")