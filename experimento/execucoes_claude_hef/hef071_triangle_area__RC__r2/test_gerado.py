import pytest
from alvo import triangle_area


# ---------------------------------------------------------------------------
# R1 - Triângulo válido: retorna a área arredondada em 2 casas decimais
# ---------------------------------------------------------------------------

def test_r1_triangulo_3_4_5_retorna_6_00():
    assert triangle_area(3, 4, 5) == 6.00


def test_r1_triangulo_equilatero_unitario():
    # s = 1.5, area = sqrt(1.5 * 0.5**3) = 0.4330... -> 0.43
    assert triangle_area(1, 1, 1) == 0.43


def test_r1_triangulo_equilatero_2():
    # area = sqrt(3)/4 * 4 = 1.732... -> 1.73
    assert triangle_area(2, 2, 2) == 1.73


def test_r1_triangulo_isosceles():
    # s = 4, area = sqrt(4 * 2 * 2 * 0) ... usar um isósceles válido real
    # (5, 5, 6): s = 8, area = sqrt(8*3*3*2) = sqrt(144) = 12.0
    assert triangle_area(5, 5, 6) == 12.00


def test_r1_arredondamento_duas_casas():
    # (2, 3, 4): s = 4.5, area = sqrt(4.5*2.5*1.5*0.5) = sqrt(8.4375) = 2.9047... -> 2.9
    assert triangle_area(2, 3, 4) == 2.9


def test_r1_ordem_dos_lados_nao_altera_resultado():
    assert triangle_area(5, 4, 3) == triangle_area(3, 4, 5) == 6.00
    assert triangle_area(4, 5, 3) == 6.00


def test_r1_retorna_float():
    assert isinstance(triangle_area(3, 4, 5), float)


def test_r1_lados_decimais():
    # (0.5, 0.5, 0.5): s = 0.75, area = sqrt(0.75*0.25**3) = 0.1082... -> 0.11
    assert triangle_area(0.5, 0.5, 0.5) == 0.11


# ---------------------------------------------------------------------------
# R2 - Triângulo inválido: retorna -1
# Condição: a + b <= c  OR  a + c <= b  OR  b + c <= a
# ---------------------------------------------------------------------------

def test_r2_exemplo_1_2_10_retorna_menos_1():
    assert triangle_area(1, 2, 10) == -1


# Ramo 1: a + b <= c (lado c dominante)
def test_r2_soma_a_b_menor_que_c():
    assert triangle_area(1, 2, 10) == -1


def test_r2_soma_a_b_igual_c_limite():
    # a + b == c -> inválido (limite exato, comparação "<=")
    assert triangle_area(1, 2, 3) == -1


def test_r2_soma_a_b_um_acima_de_c_valido():
    # a + b == c + 1 -> válido, logo não cai no ramo de inválido
    assert triangle_area(2, 3, 4) == 2.9


# Ramo 2: a + c <= b (lado b dominante)
def test_r2_soma_a_c_menor_que_b():
    assert triangle_area(1, 10, 2) == -1


def test_r2_soma_a_c_igual_b_limite():
    assert triangle_area(1, 3, 2) == -1


# Ramo 3: b + c <= a (lado a dominante)
def test_r2_soma_b_c_menor_que_a():
    assert triangle_area(10, 1, 2) == -1


def test_r2_soma_b_c_igual_a_limite():
    assert triangle_area(3, 1, 2) == -1


# Cobertura de combinações de ramos (um teste por ramo, cada outro lado varia)
def test_r2_todas_as_permutacoes_invalidas():
    for args in [(1, 2, 10), (1, 10, 2), (10, 1, 2)]:
        assert triangle_area(*args) == -1


# ---------------------------------------------------------------------------
# R2 - Casos-limite com lados zero e negativos (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r2_lados_todos_zero():
    # 0 + 0 <= 0 -> inválido
    assert triangle_area(0, 0, 0) == -1


def test_r2_um_lado_zero():
    # (0, 3, 3): a + b = 3 <= c = 3 -> inválido
    assert triangle_area(0, 3, 3) == -1


def test_r2_lado_negativo():
    # (-1, 2, 2): a + b = 1 <= c = 2 -> inválido
    assert triangle_area(-1, 2, 2) == -1


def test_r2_todos_negativos():
    assert triangle_area(-3, -4, -5) == -1


def test_r2_lado_zero_com_outros_positivos_valido_por_soma():
    # (0, 1, 1): a + b = 1 <= c = 1 -> inválido (limite)
    assert triangle_area(0, 1, 1) == -1


# ---------------------------------------------------------------------------
# Ramos de caminho: branch de retorno -1 vs. cálculo da área
# ---------------------------------------------------------------------------

def test_caminho_retorno_antecipado_nao_calcula_area():
    # Quando inválido, o retorno é exatamente o inteiro -1
    resultado = triangle_area(1, 2, 10)
    assert resultado == -1
    assert isinstance(resultado, int)


def test_caminho_calculo_area_retorna_float_arredondado():
    resultado = triangle_area(3, 4, 5)
    assert isinstance(resultado, float)
    assert resultado == round(resultado, 2)


# ---------------------------------------------------------------------------
# Entradas de tipos não numéricos (comportamento atual: TypeError propagado)
# ---------------------------------------------------------------------------

def test_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        triangle_area("3", 4, 5)


def test_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        triangle_area(None, 4, 5)
