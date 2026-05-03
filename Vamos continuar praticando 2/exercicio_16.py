# 16. Leia um valor e: Mostre o tipo; Se for numérico (após conversão) → mostre o quadrado.

valor=input("Digite um valor: ")
print("tipo: ", type(valor))
if valor.isdigit():
    conversao=int(valor)
    print("quadrado: ", conversao ** 2)
else:
    print("não é numérico")