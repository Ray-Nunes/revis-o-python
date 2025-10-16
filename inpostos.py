produtos = {
    "celular":500,
    "relogio":200,
    "bolça":90
}

chaves = list(produtos.keys())
valores = list(produtos.values())

print("Escolha um desses produtos")

quantidade = len(produtos)

for quantidade_produtos in range(quantidade):
    print(f"{quantidade_produtos + 1} - {chaves[quantidade_produtos]}")

opcao = int(input("Sua escolha: "))

def funcao_inposto(opcao):
    inposto = (valores[opcao - 1] * 0.15) + valores[opcao - 1]
    return inposto

print("===== NOTA FISCAL =====")
print(f"SEU PRUDUTO: {chaves[opcao - 1]}")
print(f"VALOR SEM INPOSTO: {valores[opcao - 1]}")
print(f"VALOR COM INPOSTO: {funcao_inposto(opcao)}")