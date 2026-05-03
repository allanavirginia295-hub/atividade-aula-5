# 20. Leia um valor e: verifique se ele está entre 0 e 100, caso o número esteja fora do intervalo, mostre na tela o valor.

valor=int(input("Digite um número: "))
if valor >= 0 and valor <= 100:
    print("O valor está dentro do intervalo")
else:
    print(valor)