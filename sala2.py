nota1=float(input("Digite a primeira nota: "))
nota2=float(input("Digite a segunda nota: "))

media = (nota1 + nota2)/2

if media >= 6.0:
    print("Aprovado com média %.2f." %(media))
else:
    notaexame=float(input("Digite a nota do exame: "))
    novamedia = (media + notaexame)/2

if media >= 5.0:
    print("Aprovado com média %.2f." %(novamedia))
else:
    print("Reprovado com média %.2f." %(novamedia))