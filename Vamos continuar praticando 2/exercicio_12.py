# 12. Leia dois números e: Mostre a soma; Mostre qual é maior ou se são iguais.

num1=int(input("Digite o primeiro número: "))
num2=int(input("Digite o segundo número: "))
soma=num1 + num2
print("A soma dos números é:", soma)
if num1 > num2:
    print("O maior número é:", num1)
elif num2 > num1:
    print("O maior número é:", num2)
else:
    print("Os números são iguais")