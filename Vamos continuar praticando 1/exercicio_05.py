# Entradas: -15, -5, 0, 3

a = int(input("Digite o primeiro número: "))
if(a < 0):
    if(a < -10):
        print("muito negativo")
    else:
        print("negativo")
else:
    print("positivo ou zero")