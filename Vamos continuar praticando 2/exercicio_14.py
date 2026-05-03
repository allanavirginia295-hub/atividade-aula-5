# 14. Leia um valor e: Converta para inteiro; Se for múltiplo de 3→ "Múltiplo de 3"; Senão → "Não é múltiplo".

valor=int(input("Digite um valor: "))
conversao=int(valor)
if(conversao % 3 == 0):
    print("O valor é múltiplo de 3")
else:
    print("O valor não é múltiplo de 3")