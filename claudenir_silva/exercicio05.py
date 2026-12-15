# SOMAR TEMPERATURAS
soma = 0
negativas = 0
contador = 0

while contador < 5:
    temperatura = float(input("Digite a temperatura: "))

    soma += temperatura

    if temperatura < 0:
        negativas += 1

    contador += 1
# RESULTADOS
media = soma / 5
print("\n--- RESUMO DAS TEMPERATURAS ---")
print("Soma das temperaturas:", f"{soma:.2f}")
print("Média das temperaturas:", f"{media:.2f}")
print("Quantidade de temperaturas negativas:", negativas)
print("Fim do programa!")