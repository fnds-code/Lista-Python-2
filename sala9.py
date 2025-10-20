n1 = int(input("Digite o primeiro número inteiro: "))
n2 = int(input("Digite o segundo número inteiro: "))

print("Números divisíveis por 4 ou 5:")

if n1 % 4 == 0 or n1 % 5 == 0:
    print(n1)

if n2 % 4 == 0 or n2 % 5 == 0:
    print(n2)