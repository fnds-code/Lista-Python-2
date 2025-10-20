a = float(input("Digite o valor de A: "))
b = float(input("Digite o valor de B: "))
c = float(input("Digite o valor de C: "))

delta = (b**2) - (4 * a * c)

if a == 0 or delta < 0:
    print("Não foi possível calcular as raízes reais.")
else:
    print(f"Raiz 1 (x1): {(-b + (delta ** 0.5)) / (2 * a)}")
    print(f"Raiz 2 (x2): {(-b - (delta ** 0.5)) / (2 * a)}")