produtos = {
    "sapato": 100,
    "bolca": 20,
    "lapis": 5
}

opcao = int(input("Digite a posição (1, 2 ou 3): "))

# Converte as chaves e valores em listas
chaves = list(produtos.keys())
valores = list(produtos.values())

def desconto(opcao):
    valor_desconto = valores[opcao - 1] - (valores[opcao - 1] * 0.10)
    if opcao >= 1 and opcao <= len(valores):

        return (f"O produto é: '{chaves[opcao - 1]}' O valor é: '{valores[opcao - 1]}' valor com desconto: {valor_desconto}")    

print(desconto(opcao))