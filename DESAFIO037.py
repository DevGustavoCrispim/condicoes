num = int(input("Digite um número: "))
print("""Digite a conversão que você deseja: 
[ 1 ] Binário
[ 2 ] Octa
[ 3 ] Hexadecimal""")
opcao_escolhida = int(input("Opção desejada: "))
if opcao_escolhida == 1:
    print("O número {} em BINÁRIO é {}".format(num,bin(num)))
elif opcao_escolhida == 2:
    print(f"O número {num} em OCTA é {oct(num)}")
elif opcao_escolhida == 3:
    print(f"O número {num} em HEXADECIMAL é {hex(num)[2:]}")
else:
    print("Nenhuma opção selecionada")
