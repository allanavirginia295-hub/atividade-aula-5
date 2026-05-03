# 23. Leia três números inteiros informados pelo usuário. Exiba em ordem decrescente o resto da divisão por 3.

num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))
num3 = int(input("Digite o terceiro número: "))

resto1 = num1 % 3
resto2 = num2 % 3
resto3 = num3 % 3

restos = [resto1, resto2, resto3]

restos.sort(reverse=True)

print("Restos em ordem decrescente:", restos)