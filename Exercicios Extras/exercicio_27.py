# 27. Leia dois números informados pelo usuário. Se ambos forem positivos, calcule e exiba a soma entre eles 
# Caso contrário, calcule e exiba o produto entre eles.



num1 = int(input("Digite um número: "))
num2 = int(input("Digite outro número: "))
if num1 > 0 and num2 > 0:
    soma = num1 + num2
    print("Soma: ", soma)
else:
    mult = num1 * num2
    print("Produto: ", mult)
    