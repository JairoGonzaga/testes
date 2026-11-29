import pytest
from alvo import starts_one_ends


# R1 — Para n == 1, o retorno é 1 (caminho do if).
def test_r1_n_igual_a_1_retorna_1():
    assert starts_one_ends(1) == 1


# R1 — Para n >= 2, o retorno é 18 * 10 ** (n - 2) (caminho do return final).
def test_r1_n_igual_a_2_retorna_18():
    assert starts_one_ends(2) == 18


def test_r1_n_igual_a_3_retorna_180():
    assert starts_one_ends(3) == 180


def test_r1_n_igual_a_4_retorna_1800():
    assert starts_one_ends(4) == 1800


def test_r1_n_igual_a_5_retorna_18000():
    assert starts_one_ends(5) == 18000


# R1 — Valores-limite ao redor da fronteira do if (n == 1 vs n != 1).
def test_r1_fronteira_inferior_n_0_usa_ramo_geral():
    # n == 0 não é tratado pelo if; 10 ** (-2) produz float.
    assert starts_one_ends(0) == pytest.approx(18 * (10 ** -2))


def test_r1_fronteira_n_menor_que_1_negativo_usa_ramo_geral():
    assert starts_one_ends(-1) == pytest.approx(18 * (10 ** -3))


def test_r1_fronteira_superior_n_2_nao_usa_ramo_if():
    # Logo acima do limite do if: deve usar o retorno geral, não retornar 1.
    assert starts_one_ends(2) != 1
    assert starts_one_ends(2) == 18


# R1 — Entradas de tipo não inteiro seguem a mesma fórmula (sem validação no código).
def test_r1_entrada_float_1_0_retorna_1():
    # 1.0 == 1 é True, portanto cai no ramo do if.
    assert starts_one_ends(1.0) == 1


def test_r1_entrada_float_2_0_retorna_18():
    assert starts_one_ends(2.0) == 18


def test_r1_entrada_float_nao_inteira_usa_potencia_float():
    # 2.5 não é igual a 1, cai no ramo geral com expoente não inteiro.
    assert starts_one_ends(2.5) == pytest.approx(18 * (10 ** 0.5))


# R1 — Entradas inválidas: o código não as trata explicitamente.
def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        starts_one_ends(None)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        starts_one_ends("2")
