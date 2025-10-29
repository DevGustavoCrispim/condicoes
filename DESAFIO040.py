nota1 = float(input("Digite a primeira nota do primeiro bimestre: "))
nota2 = float(input("Digite a segunda nota do segundo bimestre: "))
nota3 = float(input("Digite a terceira nota do terceiro bimestre: "))
nota4 = float(input("Digite a quarta nota do quarto bimestre: "))
media = (nota1 + nota2 + nota3 + nota4) / 4
print("A media do aluno foi {}".format(media))
if media < 5.0:
    print("REPROVADO")
elif media == 5.0 or media < 6.9 :
    print("RECUPERAÇÃO")
else:
    print("APROVADO")