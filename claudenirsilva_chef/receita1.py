
# Desafio DevChef - Receita #1
# Espaguete de Abobrinha ao Molho Bolonhesa

print(70 * "-")
titulo = "FICHA TÉCNICA DIGITAL - REFEIÇÕES PRÁTICAS (ORANGO)"
print("-" + titulo.center(68) + "-")
print(70 * "-")

receita = "Espaguete de Abobrinha ao Molho Bolonhesa"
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

# Espaguete de abobrinha
abobrinhas = 2 * fator
azeite_espaguete = 1 * fator
cebola_espaguete = 0.5 * fator

# Molho bolonhesa
patinho = 500 * fator
cebola_molho = 0.5 * fator
azeite_molho = 2 * fator
tomate_latas = 2 * fator
alho = 1 * fator


# CALCULO DO TEMPO DE PREPARO
# Tempos estimados em minutos

tempo_preparacao = 15
tempo_molho = 25
tempo_finalizacao = 5

tempo_total = (tempo_preparacao + tempo_molho + tempo_finalizacao)


# EXIBICAO DA FICHA TECNICA

print(f"RECEITA: {receita}")
print(f"Chefe Responsável: {nome}")
print(f"Rendimento: {rendimento} porção(ões)")
print(f"Tempo total de preparo: {tempo_total} minutos")

print(70 * "-")

print("INGREDIENTES NECESSÁRIOS\n")
print("* Para o espaguete de abobrinha:")
print(f"- {abobrinhas:.1f} abobrinhas médias")
print(f"- {azeite_espaguete:.1f} colheres (sopa) de azeite de oliva")
print(f"- {cebola_espaguete:.1f} cebola picada (opcional)")
print("- sal a gosto")
print("- pimenta-do-reino a gosto")

print("\n")

print("* Para o molho à bolonhesa:")
print(f"- {patinho:.1f}g de carne moída (patinho)")
print(f"- {cebola_molho:.1f} cebola picada")
print(f"- {azeite_molho:.1f} colheres (sopa) de azeite de oliva")
print(f"- {tomate_latas:.1f} latas de tomate pelado com líquido (cerca de 400g cada)")
print(f"- {alho:.1f} dente de alho picado")
print("- Páprika defumada a gosto")
print("- Noz-moscada ralada na hora a gosto")
print("- Sal e pimenta-do-reino moida na hora a gosto")
print("- Folhas de MAnjericão fresco (opcional)")
print("\n")

print("PASSO A PASSO")
passo_a_passo = """
Antes de iniciar, organize todos os ingredientes e utensílios com a técnica da mise en place (prática de deixar ingredientes, utensílios e preparos organizados e prontos antes de começar a cozinhar, para ter mais agilidade, segurança e precisão em todas as etapas da receita). Comece pelo molho à bolonhesa: aqueça duas colheres de azeite em uma panela média. Acrescente a carne moída e sele bem, mexendo para que ela doure por igual e solte seus sucos. Adicione a páprica defumada e misture. Em seguida, entre com a cebola e o alho picados, refogando até que fiquem levemente dourados e macios. Tempere com sal, pimenta-do-reino e noz-moscada a gosto.

Adicione as latas de tomate pelado com o líquido e misture bem, quebrando os tomates com a espátula. Abaixe o fogo e cozinhe lentamente por 20 a 25 minutos, mexendo ocasionalmente para evitar que o molho grude no fundo da panela. Se necessário, adicione um pouco de água para manter a textura encorpada. No final, finalize com folhas de manjericão fresco e mantenha o molho aquecido até a montagem.

Enquanto o molho cozinha, prepare o espaguete de abobrinha. Lave bem as abobrinhas, retire as pontas e utilize um ralador tipo Julienne para formar tiras finas, semelhantes ao espaguete, descartando a parte central com sementes. Aqueça uma colher de azeite em uma frigideira grande e, quando estiver bem quente, adicione as tiras de abobrinha. Refogue por 2 a 3 minutos em fogo alto, mexendo delicadamente. O objetivo é deixá-las levemente macias, mas ainda firmes. Tempere com sal e pimenta-do-reino a gosto e desligue o fogo.

Para servir, distribua o espaguete de abobrinha nos pratos, cubra com o molho bolonhesa ainda quente e finalize com folhas de manjericão fresco. Se desejar, adicione um fio de azeite ou queijo parmesão ralado por cima. Essa receita é uma excelente opção low carb, com baixíssimas calorias, perfeita para quem busca uma alimentação saudável, sem abrir mão do sabor.
"""
print(passo_a_passo)

print(70 * "-")