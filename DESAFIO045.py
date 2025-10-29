import random
from time import sleep
print("J-O-K-E-M-P-O")
jokempo_jogador = str(input("Escolha - Pedra, Papel ou Tesoura: "))
jokempo_computador = random.choice(["Pedra","Papel","Tesoura"])
print("Você escolheu {}!".format(jokempo_jogador))
print("Processando...")
sleep(3)
print("O computador escolheu {}!".format(jokempo_computador))
if jokempo_jogador == "Pedra" and jokempo_computador == "Pedra":
    print("Empate")
elif jokempo_jogador == "Papel" and jokempo_computador == "Papel":
    print("Empate")
elif jokempo_jogador == "Tesoura" and jokempo_computador == "Tesoura":
    print("Empate")
elif jokempo_jogador == "Pedra" and jokempo_computador == "Tesoura":
    print("Jogador ganhou!")
elif jokempo_jogador == "Tesoura" and jokempo_computador == "Papel":
    print("Jogador ganhou!")
elif jokempo_jogador == "Papel" and jokempo_computador == "Pedra":
    print("Jogador ganhou!")
elif jokempo_computador == "Pedra" and jokempo_jogador == "Tesoura":
    print("Computador ganhou!")
elif jokempo_computador == "Tesoura" and jokempo_jogador == "Papel":
    print("Computador ganhou!")
elif jokempo_computador == "Papel" and jokempo_jogador == "Pedra":
    print("Computador ganhou!")
else:
    print("Algumas das escolha não é permitido, por favor reinicie o jogo!")


