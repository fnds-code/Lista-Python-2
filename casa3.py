nota_original = float(input("Digite a nota do aluno: "))

parte_inteira = int(nota_original)
parte_decimal = nota_original - parte_inteira

if parte_decimal > 0.5:
    nota_final = float(parte_inteira + 1)
else:
    nota_final = float(parte_inteira)

print(f"Nota arredondada: {nota_final:.1f}")