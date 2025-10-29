from time import sleep
ano_nascimento = int(input("Digite a sua data de nascimento: "))
idade = 2025 - ano_nascimento
idade_alistamento = 18
print(" ")
print("PROCESSANDO...")
sleep(3)
print(" ")
print("Você tem {} anos!".format(idade))
if idade == 18:
    print("Você tem que se alistar")
elif idade <= 17:
    ano_alistamento1 = 18 + ano_nascimento
    falta_ano = ano_alistamento1 - 2025
    print("Ainda vai se alistar, você alistará no ano {}, falta ainda {} anos para você se alistar".format(ano_alistamento1,falta_ano))
else:
    ano_alistamento2 = 18 + ano_nascimento
    passou_ano = 2025 - ano_alistamento2
    print("Passou o tempo, você deveria ter se alistado no ano {}, passou {} anos!".format(ano_alistamento2, passou_ano))
