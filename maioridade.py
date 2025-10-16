idade = int(input("Qual sua idade: "))

def verifica_idade(idade):
    if(idade >= 18):
        return "Maior de idade"
    else:
        return "Menor de idade" 

print(verifica_idade(idade))