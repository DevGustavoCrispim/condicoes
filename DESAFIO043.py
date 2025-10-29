import math
peso = float(input("Digite o seu peso: "))
altura = float(input("Digite a sua altura: "))
print(" ")
calculo_altura = altura ** 2
imc = (peso / calculo_altura)
print("Peso IMC: {:.2f}".format(imc))
print(" ")
if imc < 18.5:
    print("Abaixo do peso")
elif imc > 18.5 and imc <= 24.90:
    print("Peso normal")
elif imc > 25 and imc <= 29.90:
    print("Sobrepeso")
elif imc > 30 and imc <= 34.90:
    print("Obesidade grau I")
elif imc > 35 and imc <= 39.90:
    print("Obesidade grau II")
else:
    print("Obesidade grau III")