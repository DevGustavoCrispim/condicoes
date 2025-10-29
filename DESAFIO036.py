from time import sleep
print("===Minha Casa, Minha Vida===")
print(" ")
valor_casa = float(input("Digite o valor da casa: R$"))
print(" ")
salario_cliente = float(input("Digite o salário do cliente: R$"))
print(" ")
qtd_anos = int(input("Quantos anos você pretende quitar: "))
print("")
prestacao = valor_casa / (qtd_anos * 12) #Valor mensal que o cliente terá que pagar
limite = salario_cliente * 30 / 100 #30% do salário do cliente
print(" ")
print("====EMPRÉSTIMO====")
print(" ")
print("PROCESSANDO...")
sleep(3)
print("Para pagar uma casa de R${:.2f} em {} anos a prestação será de R${:.2f}".format(valor_casa, qtd_anos, prestacao))
if prestacao <= limite:
    print("Empréstimo aprovado")
else:
       print("Emprestimo não aprovado")