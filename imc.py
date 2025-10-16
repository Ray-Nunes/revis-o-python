peso = int(input("Qual é seu peso: "))
altura = float(input("Qual sua altura: "))

def imc(peso, altura):
    return peso/(altura**2)

def classificador(IMC):
    if(IMC < 18.5):
        print("Abaixo do peso")
    elif(IMC > 18.5 and IMC < 24.9):
         print("Peso normal")
    else:
         print("Acima do peso")


IMC = imc(peso, altura)
classificador(IMC)