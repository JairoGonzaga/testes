import pytest
from alvo import triangle_area


# ---------------------------------------------------------------------------
# R1 - Triângulo válido: retorna a área arredondada em 2 casas decimais
# ---------------------------------------------------------------------------

def test_r1_triangulo_retangulo_3_4_5_retorna_6_00():
    assert triangle_area(3, 4, 5) == 6.00


def test_r1_triangulo_equilatero_retorna_area_arredondada():
    # área = sqrt(3)/4 * 2^2 ≈ 1.7320508... -> 1.73
    assert triangle_area(2, 2, 2) == 1.73




def test_r1_resultado_e_arredondado_para_2_casas():
    result = triangle_area(2, 3, 4)
    assert result == round(result, 2)
    assert result == 2.90


def test_r1_resultado_e_float_em_triangulo_valido():
    result = triangle_area(3, 4, 5)
    assert isinstance(result, float)




def test_r1_triangulo_escaleno_grande():
    assert triangle_area(10, 10, 10) == 43.30


# ---------------------------------------------------------------------------
# R2 - Triângulo inválido: retorna -1
# Condição: a + b <= c  ou  a + c <= b  ou  b + c <= a
# ---------------------------------------------------------------------------

def test_r2_exemplo_da_docstring_1_2_10_retorna_menos_1():
    assert triangle_area(1, 2, 10) == -1


def test_r2_soma_de_dois_lados_menor_que_terceiro_a_b_menor_c():
    assert triangle_area(1, 2, 4) == -1


def test_r2_soma_de_dois_lados_menor_que_terceiro_a_c_menor_b():
    assert triangle_area(1, 4, 2) == -1


def test_r2_soma_de_dois_lados_menor_que_terceiro_b_c_menor_a():
    assert triangle_area(4, 1, 2) == -1


# --- Valores-limite: a + b == c (condição usa <=, logo deve ser inválido)

def test_r2_limite_a_mais_b_igual_c_retorna_menos_1():
    assert triangle_area(1, 2, 3) == -1


def test_r2_limite_a_mais_c_igual_b_retorna_menos_1():
    assert triangle_area(1, 3, 2) == -1


def test_r2_limite_b_mais_c_igual_a_retorna_menos_1():
    assert triangle_area(3, 1, 2) == -1


# --- Valores-limite: logo acima do limite (válido)

def test_r2_logo_acima_do_limite_a_mais_b_maior_c_e_valido():
    # 2 + 3 > 4 -> válido
    assert triangle_area(2, 3, 4) == 2.90


def test_r2_logo_acima_do_limite_a_mais_c_maior_b_e_valido():
    assert triangle_area(2, 4, 3) == 2.90


def test_r2_logo_acima_do_limite_b_mais_c_maior_a_e_valido():
    assert triangle_area(4, 2, 3) == 2.90


# ---------------------------------------------------------------------------
# Caminhos e casos de borda adicionais
# ---------------------------------------------------------------------------

def test_r2_lados_todos_iguais_zero_retorna_menos_1():
    # 0 + 0 <= 0 -> inválido
    assert triangle_area(0, 0, 0) == -1


def test_r2_um_lado_zero_retorna_menos_1():
    # 0 + 3 <= 4 -> inválido
    assert triangle_area(0, 3, 4) == -1


def test_r2_lado_negativo_retorna_menos_1():
    # -1 + 2 <= 2 -> inválido
    assert triangle_area(-1, 2, 2) == -1


def test_r2_todos_lados_negativos_retorna_menos_1():
    assert triangle_area(-3, -4, -5) == -1


def test_r2_lados_muito_desiguais_retorna_menos_1():
    assert triangle_area(1, 1, 100) == -1


def test_r2_ordem_dos_argumentos_nao_altera_resultado_valido():
    assert triangle_area(3, 4, 5) == triangle_area(5, 4, 3) == triangle_area(4, 5, 3) == 6.00


def test_r2_ordem_dos_argumentos_nao_altera_resultado_invalido():
    assert triangle_area(1, 2, 10) == triangle_area(10, 2, 1) == triangle_area(2, 10, 1) == -1


