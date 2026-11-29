import pytest
from alvo import right_angle_triangle


# ---------------------------------------------------------------------------
# R1 — Retorna True se os três lados formam um triângulo retângulo, False caso contrário.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_pitagoras_3_4_5_retorna_true():
    assert right_angle_triangle(3, 4, 5) is True


def test_r1_exemplo_docstring_1_2_3_retorna_false():
    assert right_angle_triangle(1, 2, 3) is False


# Caminho 1: a*a == b*b + c*c  (hipotenusa é a)
def test_r1_hipotenusa_no_primeiro_argumento_retorna_true():
    assert right_angle_triangle(5, 3, 4) is True


def test_r1_hipotenusa_no_primeiro_argumento_caso_b_igual_c_retorna_true():
    # 2*2 == 1*1 + 1*1 não vale; usar 5*5 == 3*3 + 4*4 já coberto.
    # Aqui: a=5, b=4, c=3 -> 25 == 16 + 9 -> True
    assert right_angle_triangle(5, 4, 3) is True




# Caminho 2: b*b == a*a + c*c  (hipotenusa é b)
def test_r1_hipotenusa_no_segundo_argumento_retorna_true():
    assert right_angle_triangle(3, 5, 4) is True


def test_r1_hipotenusa_no_segundo_argumento_outra_permutacao_retorna_true():
    assert right_angle_triangle(4, 5, 3) is True


# Caminho 3: c*c == a*a + b*b  (hipotenusa é c)
def test_r1_hipotenusa_no_terceiro_argumento_retorna_true():
    assert right_angle_triangle(3, 4, 5) is True


def test_r1_hipotenusa_no_terceiro_argumento_outra_permutacao_retorna_true():
    assert right_angle_triangle(4, 3, 5) is True


# Nenhum dos três ramos verdadeiro -> False
def test_r1_nenhuma_igualdade_verdadeira_retorna_false():
    assert right_angle_triangle(1, 2, 3) is False


def test_r1_triangulo_equilatero_retorna_false():
    assert right_angle_triangle(2, 2, 2) is False


def test_r1_triangulo_isosceles_nao_retangulo_retorna_false():
    assert right_angle_triangle(2, 2, 3) is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite das comparações (fronteiras dos ramos)
# ---------------------------------------------------------------------------

def test_r1_limite_quase_pitagoras_um_a_mais_retorna_false():
    # 3*3 + 4*4 = 25, 6*6 = 36 -> desvio na hipotenusa
    assert right_angle_triangle(3, 4, 6) is False


def test_r1_limite_quase_pitagoras_um_a_menos_retorna_false():
    assert right_angle_triangle(3, 4, 4) is False


def test_r1_limite_igualdade_exata_no_ramo_c_retorna_true():
    assert right_angle_triangle(6, 8, 10) is True


def test_r1_limite_igualdade_exata_escala_retorna_true():
    assert right_angle_triangle(5, 12, 13) is True


# ---------------------------------------------------------------------------
# R1 — Valores especiais: zeros, negativos, floats (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_zeros_retorna_true():
    # 0*0 == 0*0 + 0*0 -> True (comportamento atual do código)
    assert right_angle_triangle(0, 0, 0) is True


def test_r1_um_lado_zero_com_outro_quadrado_igual_retorna_true():
    # a=0, b=3, c=3: b*b == a*a + c*c -> 9 == 0 + 9 -> True
    assert right_angle_triangle(0, 3, 3) is True


def test_r1_lados_negativos_sao_aceitos_pelo_quadrado_retorna_true():
    # Quadrados eliminam o sinal: (-3)^2 + (-4)^2 == 5^2
    assert right_angle_triangle(-3, -4, 5) is True


def test_r1_lados_negativos_nao_pitagoricos_retorna_false():
    assert right_angle_triangle(-1, -2, -3) is False


def test_r1_floats_pitagoricos_exatos_retorna_true():
    assert right_angle_triangle(3.0, 4.0, 5.0) is True


def test_r1_floats_nao_pitagoricos_retorna_false():
    assert right_angle_triangle(1.0, 2.0, 3.0) is False


def test_r1_floats_com_erro_de_ponto_flutuante_retorna_false():
    # 0.1*0.1 + 0.2*0.2 != 0.3*0.3 em ponto flutuante -> comportamento atual False
    assert right_angle_triangle(0.1, 0.2, 0.3) is False


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: não há validação explícita)
# ---------------------------------------------------------------------------

def test_r1_entrada_string_levanta_typeerror():
    # "3" * "3" é TypeError em Python (multiplicação de str por str não é permitida)
    with pytest.raises(TypeError):
        right_angle_triangle("3", "4", "5")


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        right_angle_triangle(None, 4, 5)


def test_r1_argumentos_faltando_levanta_typeerror():
    with pytest.raises(TypeError):
        right_angle_triangle(3, 4)


def test_r1_argumento_extra_levanta_typeerror():
    with pytest.raises(TypeError):
        right_angle_triangle(3, 4, 5, 6)


def test_r1_lista_como_entrada_levanta_typeerror():
    with pytest.raises(TypeError):
        right_angle_triangle([3], [4], [5])
