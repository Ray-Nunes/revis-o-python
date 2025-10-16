try:
    valor1 = int(input("Primiero valor: "))
    valor2 = int(input("Segundo valor: "))
    resultado = valor1 / valor2
    print(resultado)

except ValueError:
    print("Erro: Digite um número inteiro valido.")
except ZeroDivisionError:
    print("Erro: Divisor por 0 não é permitido.")