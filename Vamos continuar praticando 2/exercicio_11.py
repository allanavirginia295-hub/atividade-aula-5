# 11. Leia um número e: Se for par e positivo → "Par positivo"; Se for par e negativo → "Par e negativo"; Caso contrário → "Ímpar".

num=int(input("Digite um número: "))
if (num % 2 == 0 and num > 0):
    print("O número é par e positivo")
elif (num % 2 == 0 and num < 0):
    print("O número é par e negativo")
else:
    print("O número é ímpar")