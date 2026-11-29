import pytest
from alvo import right_angle_triangle


# R1 — Retorna True se os três lados formam um triângulo retângulo, False caso contrário.

def test_r1_exemplo_pitagorico_retorna_true():
    # Exemplo da docstring: 3² + 4² = 5²
    assert right_angle_triangle(3, 4, 5) is True


def test_r1_exemplo_nao_retangulo_retorna_false():
    # Exemplo da docstring: 1, 2, 3 não formam triângulo nem retângulo
    assert right_angle_triangle(1, 2, 3) is False


def test_r1_hipotenusa_em_primeira_posicao_retorna_true():
    # A ordem dos lados não deve importar para identificar o ângulo reto
    assert right_angle_triangle(5, 3, 4) is True


def test_r1_hipotenusa_em_posicao_intermediaria_retorna_true():
    assert right_angle_triangle(4, 5, 3) is True


def test_r1_triangulo_retangulo_escaleno_maior_retorna_true():
    # 5, 12, 13: outro terno pitagórico clássico
    assert right_angle_triangle(5, 12, 13) is True


def test_r1_triangulo_equilatero_retorna_false():
    # Triângulo equilátero não possui ângulo de 90 graus
    assert right_angle_triangle(2, 2, 2) is False


def test_r1_triangulo_quase_retangulo_retorna_false():
    # 3² + 4² = 25, mas 5² = 26: não é retângulo
    assert right_angle_triangle(3, 4, 5.1) is False


def test_r1_triangulo_obtuso_retorna_false():
    # 3² + 4² = 25 < 6² = 36: ângulo obtuso, não reto
    assert right_angle_triangle(3, 4, 6) is False


def test_r1_triangulo_acutangulo_retorna_false():
    # 4² + 4² = 32 > 5² = 25: ângulo agudo, não reto
    assert right_angle_triangle(4, 4, 5) is False


def test_r1_lados_com_ponto_flutuante_retangulo_retorna_true():
    # Terno pitagórico com lados não inteiros: 0.6² + 0.8² = 1.0²
    assert right_angle_triangle(0.6, 0.8, 1.0) is True


def test_r1_triangulo_retangulo_isosceles_nao_e_possivel():
    # Um triângulo retângulo isósceles tem catetos iguais; testa o caso 1, 1, sqrt(2)
    assert right_angle_triangle(1, 1, 2 ** 0.5) is True


def test_r1_escala_preserva_resultado_verdadeiro():
    # Multiplicar todos os lados por um fator positivo preserva a propriedade retângulo
    assert right_angle_triangle(6, 8, 10) is True
    assert right_angle_triangle(30, 40, 50) is True


def test_r1_escala_preserva_resultado_falso():
    assert right_angle_triangle(2, 4, 6) is False
