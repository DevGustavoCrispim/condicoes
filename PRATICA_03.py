nome = str(input("Qual é seu nome? "))
if nome == "Gustavo":
    print("Que nome bonito você tem!")
elif nome == "Maria" or nome == "Pedro" or nome == "João":
    print("Seu nome é bem popular no Brasil!")
elif nome in 'Ana Claudia Jéssica Juliana':
    print("Que nome bonito feminino")
else:
    print("Seu nome é bem normal!")
print("Seja bem-vindo {}!".format(nome))