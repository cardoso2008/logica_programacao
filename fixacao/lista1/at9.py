senha_correta = "1234"
senha_digitada = input("Digite a senha: ")

while senha_correta != senha_digitada:
    print("Senha INCORRETA. Digite novamente")
    senha_digitada = input("Digite a senha: ")
print("Usuário logado")