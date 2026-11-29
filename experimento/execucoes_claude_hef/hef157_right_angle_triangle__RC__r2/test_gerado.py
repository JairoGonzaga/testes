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


# Caminho: primeira condição verdadeira (a hipotenusa é 'a')
def test_r1_hipotenusa_no_primeiro_lado_retorna_true():
    assert right_angle_triangle(5, 3, 4) is True


# Caminho: segunda condição verdadeira (a hipotenusa é 'b')
def test_r1_hipotenusa_no_segundo_lado_retorna_true():
    assert right_angle_triangle(3, 5, 4) is True


# Caminho: terceira condição verdadeira (a hipotenusa é 'c')
def test_r1_hipotenusa_no_terceiro_lado_retorna_true():
    assert right_angle_triangle(3, 4, 5) is True


# Caminho: todas as condições falsas
def test_r1_nenhuma_condicao_verdadeira_retorna_false():
    assert right_angle_triangle(2, 3, 4) is False


# Triângulos retângulos com outros valores (pitagóricos e não inteiros)
def test_r1_outra_terna_pitagorica_5_12_13_retorna_true():
    assert right_angle_triangle(5, 12, 13) is True






# Triângulo equilátero: nenhum quadrado é soma dos outros dois
def test_r1_triangulo_equilatero_retorna_false():
    assert right_angle_triangle(2, 2, 2) is False


# Valores-limite: lados iguais a zero
def test_r1_todos_lados_zero_retorna_true():
    # 0*0 == 0*0 + 0*0 -> True
    assert right_angle_triangle(0, 0, 0) is True


def test_r1_um_lado_zero_com_outros_iguais_retorna_true():
    # a=0, b=c=1: c*c == a*a + b*b ? 1 == 0+1 -> True (b*b == a*a+c*c também)
    assert right_angle_triangle(0, 1, 1) is True


def test_r1_um_lado_zero_com_outros_diferentes_retorna_false():
    assert right_angle_triangle(0, 3, 4) is False


# Valores-limite: lados negativos (o código não os rejeita; compara quadrados)
def test_r1_lado_negativo_com_quadrados_validos_retorna_true():
    # (-3)^2 == 3^2, portanto equivale a (3, 4, 5)
    assert right_angle_triangle(-3, 4, 5) is True


def test_r1_todos_lados_negativos_pitagoricos_retorna_true():
    assert right_angle_triangle(-3, -4, -5) is True


def test_r1_lados_negativos_nao_pitagoricos_retorna_false():
    assert right_angle_triangle(-1, -2, -3) is False


# Valores-limite: comparação exata na fronteira (quase pitagórico)
def test_r1_quase_pitagorico_por_um_retorna_false():
    # 3^2 + 4^2 = 25, mas 26 != 25 (fronteira da igualdade)
    assert right_angle_triangle(3, 4, 26) is False


def test_r1_quase_pitagorico_por_menos_um_retorna_false():
    assert right_angle_triangle(3, 4, 4) is False


# Entradas com tipos não numéricos / inválidos tratados pelo código
def test_r1_entrada_string_levanta_type_error():
    # 'a'*'a' não é suportado para strings; o código levanta TypeError
    with pytest.raises(TypeError):
        right_angle_triangle("3", "4", "5")


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        right_angle_triangle(None, 4, 5)


def test_r1_entrada_faltando_argumento_levanta_type_error():
    with pytest.raises(TypeError):
        right_angle_triangle(3, 4)


def test_r1_entrada_complexa_levanta_type_error_ou_retorna_resultado():
    # Números complexos suportam multiplicação e igualdade; o comportamento atual é fixado
    resultado = right_angle_triangle(1j, 1, 1)
    assert resultado is False
