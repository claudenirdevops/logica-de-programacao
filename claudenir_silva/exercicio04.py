# SOMAR VENDAS

total_acumulado = 0.0
quantidade_vendas = 0

while True:

    try:
        valor_venda = float(input("Digite o valor da venda (0 para encerrar): R$ "))

        if valor_venda != valor_venda or valor_venda == float("inf") or valor_venda == float("-inf"):
            print("Erro: digite um valor finito.")
            continue

        if valor_venda < 0:
            print("Erro: o valor da venda não pode ser negativo.")
            continue

        if valor_venda == 0:
            break

        total_acumulado += valor_venda

        quantidade_vendas += 1

    except ValueError:
        print("Erro: digite um valor numérico válido.")

print("\nRESUMO DAS VENDAS")
print(f"Quantidade de vendas: {quantidade_vendas}")
print(f"Total acumulado: R$ {total_acumulado:.2f}")