import math

def calcular_distancia(ponto_a, ponto_b):
    return math.sqrt((ponto_b[0] - ponto_a[0])**2 + (ponto_b[1] - ponto_a[1])**2)

def classificar_triangulo(coord1, coord2, coord3):
    lado1 = calcular_distancia(coord1, coord2)
    lado2 = calcular_distancia(coord2, coord3)
    lado3 = calcular_distancia(coord3, coord1)

    if lado1 + lado2 <= lado3 or lado1 + lado3 <= lado2 or lado2 + lado3 <= lado1:
        return "Não é um triângulo válido"

    if abs(lado1 - lado2) < 1e-6 and abs(lado2 - lado3) < 1e-6:
        return "Equilátero (aproximado)"
    elif abs(lado1 - lado2) < 1e-6 or abs(lado2 - lado3) < 1e-6 or abs(lado3 - lado1) < 1e-6:
        return "Isósceles"
    else:
        return "Escaleno"

def classificar_quadrilatero(coord1, coord2, coord3, coord4):
    lado_ab = calcular_distancia(coord1, coord2)
    lado_bc = calcular_distancia(coord2, coord3)
    lado_cd = calcular_distancia(coord3, coord4)
    lado_da = calcular_distancia(coord4, coord1)

    ang1 = (coord2[0] - coord1[0]) * (coord3[0] - coord2[0]) + (coord2[1] - coord1[1]) * (coord3[1] - coord2[1])
    ang2 = (coord3[0] - coord2[0]) * (coord4[0] - coord3[0]) + (coord3[1] - coord2[1]) * (coord4[1] - coord3[1])
    ang3 = (coord4[0] - coord3[0]) * (coord1[0] - coord4[0]) + (coord4[1] - coord3[1]) * (coord1[1] - coord4[1])
    ang4 = (coord1[0] - coord4[0]) * (coord2[0] - coord1[0]) + (coord1[1] - coord4[1]) * (coord2[1] - coord1[1])

    if abs(ang1) < 1e-6 and abs(ang2) < 1e-6 and abs(ang3) < 1e-6 and abs(ang4) < 1e-6:
        if abs(lado_ab - lado_bc) < 1e-6 and abs(lado_bc - lado_cd) < 1e-6 and abs(lado_cd - lado_da) < 1e-6:
            return "Quadrado"
        else:
            return "Retângulo"
    else:
        return "Outro quadrilátero"

def sugestao_triangulo(formato):
    if formato.lower() == "equilátero":
        return [(0, 0), (2, 0), (1, 2)]
    elif formato.lower() == "isósceles":
        return [(0, 0), (4, 0), (2, 3)]
    elif formato.lower() == "escaleno":
        return [(0, 0), (4, 0), (3, 2)]
    else:
        return "Tipo inválido! Escolha: equilátero, isósceles ou escaleno."

def receber_ponto(texto):
    while True:
        valores = input(texto).split()
        if len(valores) != 2:
            print("Digite dois números separados por espaço (ex: 3 4)")
            continue
        try:
            eixo_x, eixo_y = map(int, valores)
            return (eixo_x, eixo_y)
        except ValueError:
            print("Entrada inválida, use apenas números inteiros!")
            
print("=== 1. Verificação de Triângulo ===")
coord_a = receber_ponto("Ponto A (x y): ")
coord_b = receber_ponto("Ponto B (x y): ")
coord_c = receber_ponto("Ponto C (x y): ")
print("Tipo do triângulo:", classificar_triangulo(coord_a, coord_b, coord_c))

print("\n=== 2. Verificação de Quadrilátero ===")
coord_d = receber_ponto("Ponto A (x y): ")
coord_e = receber_ponto("Ponto B (x y): ")
coord_f = receber_ponto("Ponto C (x y): ")
coord_g = receber_ponto("Ponto D (x y): ")
print("Tipo do quadrilátero:", classificar_quadrilatero(coord_d, coord_e, coord_f, coord_g))

print("\n=== 3. Sugestão de Triângulo ===")
opcao = input("Qual tipo deseja (equilátero, isósceles, escaleno)? ")
print("Coordenadas sugeridas:", sugestao_triangulo(opcao))