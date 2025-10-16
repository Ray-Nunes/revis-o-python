a = int(input("Primeiro valor: "))
b = int(input("Primeiro valor: "))

def dividir(a, b):
    try:
        resultado = a / b
        return resultado
    except ZeroDivisionError:
         return "Erro: Divisor por 0 não é permitido."

print(dividir(a, b))