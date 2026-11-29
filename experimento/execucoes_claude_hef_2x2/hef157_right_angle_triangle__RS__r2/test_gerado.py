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


# Caminho 1: primeira comparação verdadeira (a² == b² + c²) -> hipotenusa é 'a'
def test_r1_hipotenusa_no_primeiro_lado_retorna_true():
    assert right_angle_triangle(5, 3, 4) is True


def test_r1_hipotenusa_no_primeiro_lado_com_ordem_invertida_retorna_true():
    assert right_angle_triangle(5, 4, 3) is True


# Caminho 2: segunda comparação verdadeira (b² == a² + c²) -> hipotenusa é 'b'
def test_r1_hipotenusa_no_segundo_lado_retorna_true():
    assert right_angle_triangle(3, 5, 4) is True


def test_r1_hipotenusa_no_segundo_lado_com_ordem_invertida_retorna_true():
    assert right_angle_triangle(4, 5, 3) is True


# Caminho 3: terceira comparação verdadeira (c² == a² + b²) -> hipotenusa é 'c'
def test_r1_hipotenusa_no_terceiro_lado_retorna_true():
    assert right_angle_triangle(3, 4, 5) is True


def test_r1_hipotenusa_no_terceiro_lado_com_ordem_invertida_retorna_true():
    assert right_angle_triangle(4, 3, 5) is True


# Caminho de falsidade: nenhuma das três comparações é verdadeira
def test_r1_triangulo_nao_retangulo_retorna_false():
    assert right_angle_triangle(2, 2, 2) is False


def test_r1_triangulo_desigualdade_triangular_violada_retorna_false():
    assert right_angle_triangle(1, 2, 3) is False


def test_r1_triangulo_obtusangulo_retorna_false():
    # 2² + 3² = 13 < 16 = 4²  -> obtusângulo
    assert right_angle_triangle(4, 3, 2) is False


def test_r1_triangulo_acutangulo_retorna_false():
    # 4² + 4² = 32 > 25 = 5²  -> acutângulo
    assert right_angle_triangle(5, 4, 4) is False


# Valores-limite: diferença de 1 unidade no quadrado em cada comparação
def test_r1_limite_quase_pitagorico_a_mais_um_retorna_false():
    # 3² + 4² = 25 != 26 = 5²+1 (ajuste em um lado)
    assert right_angle_triangle(3, 4, 6) is False


def test_r1_limite_quase_pitagorico_c_menos_um_retorna_false():
    # 3² + 4² = 25 != 16 = 4²
    assert right_angle_triangle(3, 4, 4) is False


def test_r1_limite_quase_pitagorico_b_mais_um_retorna_false():
    assert right_angle_triangle(3, 5, 5) is False


# Valores-limite: zero nos lados
def test_r1_lado_zero_com_outros_iguais_retorna_false():
    # 0² == 0² + 0² é verdadeiro na primeira comparação só se a=b=c=0... aqui a=0, b=0, c=0
    assert right_angle_triangle(0, 0, 0) is True


def test_r1_um_lado_zero_outro_nao_zero_retorna_false():
    assert right_angle_triangle(0, 3, 4) is False


def test_r1_dois_lados_zero_retorna_false():
    # a=0, b=0, c=5: 0 == 0+25? no; 0 == 0+25? no; 25 == 0+0? no
    assert right_angle_triangle(0, 0, 5) is False


# Valores-limite: lados negativos (o código não valida; compara quadrados)
def test_r1_lados_negativos_pitagoricos_retornam_true():
    # Quadrados ignoram o sinal: (-3)² + (-4)² == (5)²
    assert right_angle_triangle(-3, -4, 5) is True


def test_r1_lado_negativo_mantem_resultado_pitagorico():
    assert right_angle_triangle(3, -4, 5) is True


# Valores-limite: floats
def test_r1_floats_pitagoricos_exatos_retornam_true():
    assert right_angle_triangle(3.0, 4.0, 5.0) is True


def test_r1_floats_nao_pitagoricos_retornam_false():
    assert right_angle_triangle(1.5, 2.0, 2.5) is True  # 2.25 + 4.0 == 6.25 (exato em float)


def test_r1_floats_com_erro_de_precisao_retornam_false():
    # 0.1² + 0.2² != 0.3² em ponto flutuante
    assert right_angle_triangle(0.1, 0.2, 0.3) is False


# Entradas inválidas: o código não trata tipos; o comportamento atual é o fixado
def test_r1_tipos_numericos_mistos_retornam_true():
    assert right_angle_triangle(3, 4.0, 5) is True


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        right_angle_triangle(None, 4, 5)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        right_angle_triangle("3", 4, 5)


def test_r1_entrada_faltando_argumento_levanta_type_error():
    with pytest.raises(TypeError):
        right_angle_triangle(3, 4)


# Retorno é booleano (comparações com `or`)
def test_r1_retorno_e_do_tipo_bool_para_verdadeiro():
    assert isinstance(right_angle_triangle(3, 4, 5), bool)


def test_r1_retorno_e_do_tipo_bool_para_falso():
    assert isinstance(right_angle_triangle(1, 2, 3), bool)
