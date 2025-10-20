n1 = int(input("Digite o primeiro número inteiro: "))
n2 = int(input("Digite o segundo número inteiro: "))
n3 = int(input("Digite o terceiro número inteiro: "))

print("Números divisíveis por 2 e 3:")

if n1 % 2 == 0 and n1 % 3 == 0:
    print(n1)

if n2 % 2 == 0 and n2 % 3 == 0:
    print(n2)

if n3 % 2 == 0 and n3 % 3 == 0:
    print(n3)