numero_chave = int(input("Digite o número chave: "))
numero_digitado = int(input("Digite um número inteiro: "))

distancia = numero_digitado - numero_chave

if distancia < 0:
    distancia = distancia * -1

print(f"A distância entre {numero_digitado} e {numero_chave} é: {distancia}")