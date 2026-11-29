"""Testes de regressão para starts_one_ends.

Fixam o comportamento atual do código em produção:
- n == 1 retorna 1
- n >= 2 retorna 18 * 10 ** (n - 2)
"""

import pytest

from alvo import starts_one_ends


# R1: contagem de inteiros de n dígitos positivos que começam ou terminam com 1


def test_r1_n1_retorna_1():
    # Caminho do if (n == 1): valor-limite inferior
    assert starts_one_ends(1) == 1


def test_r1_n2_retorna_18():
    # Primeiro valor do caminho else: 18 * 10 ** 0
    assert starts_one_ends(2) == 18


def test_r1_n3_retorna_180():
    # 18 * 10 ** 1
    assert starts_one_ends(3) == 180


def test_r1_n4_retorna_1800():
    # 18 * 10 ** 2
    assert starts_one_ends(4) == 1800


def test_r1_n5_retorna_18000():
    # 18 * 10 ** 3
    assert starts_one_ends(5) == 18000


def test_r1_n10_retorna_18_vezes_10_elevado_a_8():
    # Valor maior, confirma a fórmula geral
    assert starts_one_ends(10) == 18 * 10 ** 8


def test_r1_n20_retorna_18_vezes_10_elevado_a_18():
    # Valor grande, sem overflow em Python (inteiros arbitrários)
    assert starts_one_ends(20) == 18 * 10 ** 18


def test_r1_fronteira_entre_if_e_else_n1_versus_n2():
    # Valor-limite do comparador n == 1: n=1 cai no if, n=2 no else
    assert starts_one_ends(1) == 1
    assert starts_one_ends(2) == 18
    assert starts_one_ends(2) != starts_one_ends(1)


def test_r1_resultado_e_inteiro():
    # Tipo de retorno fixado: int
    assert isinstance(starts_one_ends(1), int)
    assert isinstance(starts_one_ends(2), int)
    assert isinstance(starts_one_ends(7), int)


def test_r1_crescimento_multiplicativo_por_10_para_n_maior_que_2():
    # Cada incremento de n >= 3 multiplica o resultado por 10
    for n in range(2, 10):
        assert starts_one_ends(n + 1) == 10 * starts_one_ends(n)


@pytest.mark.parametrize(
    "n, esperado",
    [
        (1, 1),
        (2, 18),
        (3, 180),
        (4, 1800),
        (6, 180000),
        (8, 18000000),
    ],
)
def test_r1_tabela_de_valores_esperados(n, esperado):
    assert starts_one_ends(n) == esperado


# R1 — entradas fora do domínio: o código atual não as valida.
# Fixamos o comportamento observado: n = 0 e n negativo caem no else
# e produzem 18 * 10 ** (n - 2), que para inteiros resulta em float.

def test_r1_n0_comportamento_atual_cai_no_else_com_expoente_negativo():
    # 10 ** -2 em Python é float 0.01, logo o resultado é float
    resultado = starts_one_ends(0)
    assert resultado == pytest.approx(0.18)
    assert isinstance(resultado, float)


def test_r1_n_negativo_comportamento_atual_cai_no_else():
    resultado = starts_one_ends(-1)
    assert resultado == pytest.approx(0.018)
    assert isinstance(resultado, float)
