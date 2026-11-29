import pytest
from alvo import right_angle_triangle


# ---------------------------------------------------------------------------
# R1 — Retorna True se os três lados formam um triângulo retângulo, False caso contrário.
# ---------------------------------------------------------------------------

def test_r1_exemplo_3_4_5_retorna_true():
    assert right_angle_triangle(3, 4, 5) is True


def test_r1_exemplo_1_2_3_retorna_false():
    assert right_angle_triangle(1, 2, 3) is False


def test_r1_hipotenusa_na_primeira_posicao():
    # a é a hipotenusa: a² == b² + c²
    assert right_angle_triangle(5, 3, 4) is True


def test_r1_hipotenusa_na_segunda_posicao():
    # b é a hipotenusa: b² == a² + c²
    assert right_angle_triangle(3, 5, 4) is True


def test_r1_hipotenusa_na_terceira_posicao():
    # c é a hipotenusa: c² == a² + b²
    assert right_angle_triangle(3, 4, 5) is True


def test_r1_triangulo_retangulo_escaleno_5_12_13():
    assert right_angle_triangle(5, 12, 13) is True


def test_r1_triangulo_retangulo_escalado_6_8_10():
    assert right_angle_triangle(6, 8, 10) is True


def test_r1_triangulo_nao_retangulo_equilatero():
    assert right_angle_triangle(2, 2, 2) is False


def test_r1_triangulo_nao_retangulo_isosceles():
    assert right_angle_triangle(4, 4, 5) is False


def test_r1_triangulo_nao_retangulo_proximo_de_pitagoras():
    # 3² + 4² = 25, mas 5² = 25 → retângulo; 3,4,5.1 não é
    assert right_angle_triangle(3, 4, 5.1) is False


# ---------------------------------------------------------------------------
# Caminhos do código: a*a == b*b + c*c  |  b*b == a*a + c*c  |  c*c == a*a + b*b
# ---------------------------------------------------------------------------

def test_r1_primeira_condicao_verdadeira_isolada():
    # Só a*a == b*b + c*c é verdadeira
    assert right_angle_triangle(5, 3, 4) is True


def test_r1_segunda_condicao_verdadeira_isolada():
    # Só b*b == a*a + c*c é verdadeira
    assert right_angle_triangle(4, 5, 3) is True


def test_r1_terceira_condicao_verdadeira_isolada():
    # Só c*c == a*a + b*b é verdadeira
    assert right_angle_triangle(4, 3, 5) is True


def test_r1_nenhuma_condicao_verdadeira_retorna_false():
    assert right_angle_triangle(2, 3, 4) is False


# ---------------------------------------------------------------------------
# Valores-limite e casos especiais
# ---------------------------------------------------------------------------

def test_r1_todos_zeros_retorna_true():
    # 0 == 0 + 0 em todas as comparações
    assert right_angle_triangle(0, 0, 0) is True


def test_r1_um_lado_zero_com_outros_iguais_retorna_true():
    # a=0, b=c: b² == 0 + c² → True
    assert right_angle_triangle(0, 3, 3) is True


def test_r1_um_lado_zero_com_outros_diferentes_retorna_false():
    assert right_angle_triangle(0, 3, 4) is False


def test_r1_lados_negativos_quadrado_mantem_igualdade():
    # Como o código usa quadrados, sinais negativos não alteram o resultado
    assert right_angle_triangle(-3, -4, -5) is True
    assert right_angle_triangle(-3, 4, 5) is True


def test_r1_lados_negativos_sem_pitagoras_retorna_false():
    assert right_angle_triangle(-1, -2, -3) is False


def test_r1_valores_flutuantes_retangulo_exato():
    assert right_angle_triangle(3.0, 4.0, 5.0) is True


def test_r1_valores_flutuantes_nao_retangulo():
    assert right_angle_triangle(1.5, 2.5, 3.5) is False


def test_r1_inteiros_grandes_retangulo():
    assert right_angle_triangle(300, 400, 500) is True


def test_r1_inteiros_grandes_nao_retangulo():
    assert right_angle_triangle(300, 400, 501) is False


def test_r1_limite_diferenca_de_um_no_quadrado():
    # 3² + 4² = 25; 5² = 25 (True); 4² + 4² = 32 ≠ 25 (False)
    assert right_angle_triangle(3, 4, 5) is True
    assert right_angle_triangle(3, 4, 4) is False


# ---------------------------------------------------------------------------
# Entradas inválidas: o código não valida tipos; o comportamento atual é
# propagar o erro do Python ao operar com tipos incompatíveis.
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        right_angle_triangle(None, 4, 5)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        right_angle_triangle("3", 4, 5)


def test_r1_aridade_menor_levanta_type_error():
    with pytest.raises(TypeError):
        right_angle_triangle(3, 4)


def test_r1_aridade_maior_levanta_type_error():
    with pytest.raises(TypeError):
        right_angle_triangle(3, 4, 5, 6)
