# Entradas: 9, 4, 0, -6

a = int(input("Digite o primeiro número: "))
if(a > 0):
    if(a % 3 == 0):
        print("múltiplo de 3")
    else:
        print("não múltiplo")
else:
    print("negativo ou zero")