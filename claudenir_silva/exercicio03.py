# VALIDAR NOTA
while True:
    try:
        nota = float(input("Digite a nota do aluno entre 0.0 e 10.0: "))
        if nota != nota or nota < 0 or nota > 10:
            print("Erro: a nota deve estar entre 0 e 10.\n")
            continue
        break
    except ValueError:
        print("Erro: digite um número válido.")

# REGISTRO DA NOTA
print(f"Nota {nota:.1f} registrada com sucesso!\n")