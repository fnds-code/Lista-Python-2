n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))
n3 = float(input("Digite o terceiro número: "))

lista_ordenada = sorted([n1, n2, n3])

print(f"O maior número: {lista_ordenada[2]}")
print(f"O menor número: {lista_ordenada[0]}")
print(f"O número do meio: {lista_ordenada[1]}")