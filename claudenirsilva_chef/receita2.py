
# Desafio DevChef - Receita #5
# Bruschetta  de tomates assados e manjericão

print(70 * "-")
titulo = "FICHA TÉCNICA DIGITAL - REFEIÇÕES PRÁTICAS (ORANGO)"
print("-" + titulo.center(68) + "-")
print(70 * "-")

receita = "Bruschetta  de tomates assados e manjericão"
print(f"Receita em cálculo: {receita}")

# ENTRADA DE DADOS

nome = input("Digite o seu nome: ")
porcao_original = int(input("Para quantas pessoas a receita original rende? "))
rendimento = int(input("Quantas porções você deseja preparar: "))
print("-" * 70)

# CALCULO DO FATOR DE PROPORCAO

fator = rendimento / porcao_original

# CALCULO DOS INGREDIENTES
# Quantidades da receita original multiplicadas pelo fator

baguete = 1 * fator
tomates = 2 * fator
queijo = 100 * fator
azeite = 1 * fator

# CALCULO DO TEMPO DE PREPARO
# Tempos estimados em minutos

tempo = 30

# EXIBICAO DA FICHA TECNICA

print(f"RECEITA: {receita}")
print(f"Chefe Responsável: {nome}")
print(f"Rendimento: {rendimento} porção(ões)")
print(f"Tempo total de preparo: {tempo} minutos")

print(70 * "-")

print("INGREDIENTES NECESSÁRIOS\n")

print(f"- {baguete:.1f} pão italiano ou baguete")
print(f"- {tomates:.1f} tomates frescos")
print(f"- {queijo:.1f}g de queijo muçarela (fatiado ou ralado)")
print(f"- {azeite:.1f} colher(es) de sopa de azeite de oliva extra virgem")
print("- folhas frescas de manjericão a gosto")
print("- sal a gosto")
print("- pimenta-do-reino a gosto")

print("\n")

print("PASSO A PASSO")
passo_a_passo = """
Para o preparo do pão, comece cortando o pão em fatias diagonais de aproximadamente um dedo de espessura. Aqueça bem uma frigideira e adicione um fio de azeite, para tostar as fatias de pão dos dois lados. O pão deve ficar crocante por fora e macio por dentro. Tempere levemente com sal e pimenta-do-reino.

Para o preparo dos tomates, pegue uma tigela, coloque os tomates cortados em pedaços menores. Regue com azeite de oliva, adicione o queijo ralado, tempere com sal, pimenta-do-reino e finalize com folhas de manjericão fresco. Esse processo concentra o sabor adocicado dos tomates e realça o aroma do manjericão.

Por fim, monte a bruschetta. Adicione uma porção generosa da mistura no pão. Leve novamente ao forno a 200 °C por 10 a 15 minutos. Sirva ainda quente e aproveite cada mordida.
"""
print(passo_a_passo)

print(70 * "-")