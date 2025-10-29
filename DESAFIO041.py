from datetime import date
from time import sleep
ano_nascimento = int(input("Digite o ano que você nasceu: "))
idade = date.today().year - ano_nascimento
print("PROCESSANDO...")
sleep(3)
print(" ")
print("Você tem {} anos!".format(idade))
if idade <= 9:
    print("Sua categoria é Mirim")
elif idade <= 14:
    print("Sua categoria é Infantil")
elif idade <= 19:
    print("Sua categoria é Junior")
else:
    print("Master")