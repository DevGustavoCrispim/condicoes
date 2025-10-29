nome = str(input("Qual é seu nome? "))
print("Meu nome é {}".format(nome))
if nome == "Gustavo":
    print("Que nome bonito você tem!")
elif nome == "Pedro" or nome == "Maria" or nome == "João":
    print("Seu nome é bem popular no Brasil!")
else:
    print("Seu nome é bem normal!")
print("Seja bem-vindo {}!".format(nome))
