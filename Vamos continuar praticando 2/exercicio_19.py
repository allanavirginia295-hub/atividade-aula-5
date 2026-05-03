# 19. Leia dois números e: Verifique se são iguais ou diferentes. Sendo diferentes mostre a diferença entre eles.

num1=int(input("Digite o primeiro número: "))
num2=int(input("Digite o segundo número: "))
if (num1 != num2):
    print("A diferença entre os números é:", num1 - num2)
else:
    print("Os números são iguais")