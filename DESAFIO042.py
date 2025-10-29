p_segmento = float(input("Primeiro segmento: "))
s_segmento = float(input("Segundo segmento: "))
t_segmento = float(input("Terceiro segmento: "))
print(" ")
if p_segmento < s_segmento + t_segmento and s_segmento < p_segmento + t_segmento and t_segmento < p_segmento + s_segmento:
    print("Pode formar um triângulo!")
    if p_segmento == s_segmento and s_segmento == t_segmento:
        print("Tipo de triângulo: Equilátero")
    elif p_segmento!= s_segmento and s_segmento != t_segmento and t_segmento != p_segmento:
        print("Tipo de Triângulo: Escaleno")
    else:
        print("Tipo de Triângulo: Isósceles")
else:
    print("Não forma um triângulo!")