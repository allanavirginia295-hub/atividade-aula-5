# 28. Leia um valor informado pelo usuário. Verifique o tipo da variável; Caso seja possível interpretá-lo como um valor numérico: 
# Se for um número inteiro, exiba o dobro; Caso seja a um um número real, exiba a metade; Caso não seja possível interpretar como número,
# exiba: "Tipo invalido".

valor=input("Digite um valor: ")

try:
    conversao_float=float(valor)
    
    if conversao_float.is_integer():
        print("Tipo: ", type(int(conversao_float)))
        print("Dobro: ", int(conversao_float) * 2)
    else:
        print("Tipo: ", type(conversao_float))
        print("Metade: ", conversao_float / 2)
except ValueError:
    print("Tipo inválido")
        