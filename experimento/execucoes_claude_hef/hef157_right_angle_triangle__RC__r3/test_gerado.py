import pytest
from alvo import right_angle_triangle


# ---------------------------------------------------------------------------
# R1 — Retorna True se os três lados formam um triângulo retângulo, False caso contrário.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_3_4_5_retorna_true():
    assert right_angle_triangle(3, 4, 5) is True


def test_r1_exemplo_docstring_1_2_3_retorna_false():
    assert right_angle_triangle(1, 2, 3) is False


# Caminho 1: primeira condição verdadeira (a² == b² + c²) — hipotenusa é a
def test_r1_hipotenusa_no_primeiro_argumento_retorna_true():
    assert right_angle_triangle(5, 3, 4) is True


def test_r1_hipotenusa_no_primeiro_argumento_permutacao_retorna_true():
    assert right_angle_triangle(5, 4, 3) is True


# Caminho 2: segunda condição verdadeira (b² == a² + c²) — hipotenusa é b
def test_r1_hipotenusa_no_segundo_argumento_retorna_true():
    assert right_angle_triangle(3, 5, 4) is True


def test_r1_hipotenusa_no_segundo_argumento_permutacao_retorna_true():
    assert right_angle_triangle(4, 5, 3) is True


# Caminho 3: terceira condição verdadeira (c² == a² + b²) — hipotenusa é c
def test_r1_hipotenusa_no_terceiro_argumento_retorna_true():
    assert right_angle_triangle(3, 4, 5) is True


def test_r1_hipotenusa_no_terceiro_argumento_permutacao_retorna_true():
    assert right_angle_triangle(4, 3, 5) is True


# Caminho de falha: nenhuma condição verdadeira
def test_r1_triangulo_nao_retangulo_retorna_false():
    assert right_angle_triangle(2, 2, 2) is False


def test_r1_triangulo_escaleno_nao_retangulo_retorna_false():
    assert right_angle_triangle(4, 5, 6) is False


# Valores-limite: quase retângulo (diferença mínima de 1 nos quadrados)
def test_r1_quase_retangulo_um_a_mais_retorna_false():
    # 3² + 4² = 25, 5² = 25 -> retângulo; 6² = 36 != 25 -> não retângulo
    assert right_angle_triangle(3, 4, 6) is False


def test_r1_quase_retangulo_um_a_menos_retorna_false():
    assert right_angle_triangle(3, 4, 4) is False


# Valores-limite: lados iguais a zero
def test_r1_todos_lados_zero_retorna_true():
    # 0 == 0 + 0 é verdadeiro para qualquer condição
    assert right_angle_triangle(0, 0, 0) is True


def test_r1_lado_zero_com_outros_lados_iguais_retorna_true():
    # a=0, b=c=0 -> primeira condição: 0 == 0 + 0 -> True
    assert right_angle_triangle(0, 0, 0) is True


def test_r1_lado_zero_sem_igualdade_retorna_false():
    # a=0, b=3, c=4 -> 0 != 9+16, 9 != 0+16, 16 != 0+9
    assert right_angle_triangle(0, 3, 4) is False


# Valores-limite: lados negativos (quadrados ignoram sinal)
def test_r1_lado_negativo_respeita_quadrado_retorna_true():
    # (-3)² + 4² = 25 = 5²
    assert right_angle_triangle(-3, 4, 5) is True


def test_r1_todos_lados_negativos_retorna_true():
    assert right_angle_triangle(-3, -4, -5) is True


def test_r1_lados_negativos_sem_relacao_retorna_false():
    assert right_angle_triangle(-1, -2, -3) is False


# Valores não inteiros (ponto flutuante)


def test_r1_pontos_flutuantes_nao_retangulo_retorna_false():
    assert right_angle_triangle(1.0, 1.0, 1.0) is False


# Tipos de retorno: sempre booleano
def test_r1_retorno_e_do_tipo_bool_para_verdadeiro():
    assert isinstance(right_angle_triangle(3, 4, 5), bool)


def test_r1_retorno_e_do_tipo_bool_para_falso():
    assert isinstance(right_angle_triangle(1, 2, 3), bool)


# Entradas inválidas: o código não as trata explicitamente; fixa-se o comportamento
# atual (TypeError proveniente da multiplicação/adição de tipos incompatíveis).
def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        right_angle_triangle(None, 4, 5)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        right_angle_triangle("3", 4, 5)


def test_r1_quantidade_insuficiente_de_argumentos_levanta_type_error():
    with pytest.raises(TypeError):
        right_angle_triangle(3, 4)
