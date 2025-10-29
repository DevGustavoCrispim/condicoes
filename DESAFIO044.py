valor_poroduto = float(input("Digite o preço do produto: R$ "))
condicao_pagamento = str(input("""Informe a forma de pagamento: 

[1] Dinheiro/Cheque
[2] Cartão
[3] 2x Cartão
[4] 3x ou mais no Cartão

Digite a opção de pagamento: """))
print("Opção escolhida {}".format(condicao_pagamento))
if condicao_pagamento == "1":
    print("O valor pago será de R${:.2f}".format(valor_poroduto * (1 - 0.10)))
elif condicao_pagamento == "2":
    print("O valor pago será de R${:.2f}".format(valor_poroduto * (1 - 0.05)))
elif condicao_pagamento == "3":
    parcela1 = 2
    valor_parcela1 = valor_poroduto / parcela1
    print("O valor pago será de R${:.2f}, com o parcela de {} as prestações ficará R${:.2f}".format(valor_poroduto, parcela1, valor_parcela1))
elif condicao_pagamento == "4":
    parcela2 = int(input("Digite a quantidade parcela que deseja: "))
    valor_juros = valor_poroduto + (valor_poroduto * 0.20)
    valor_parcela2 = valor_juros / parcela2
    print("O valor total será de R${:.2f}, com a escolha de parcelamento em {} as prestações ficara R${:.2f}".format(valor_juros, parcela2, valor_parcela2))
else:
    print(" ")


