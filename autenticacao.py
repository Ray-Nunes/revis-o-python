def autenticacao(email, senha):
    return email == "admin" and senha == "admin"

email = input("Qual o seu email: ")
senha = input("Qual a sua senha: ")

print(autenticacao(email, senha))