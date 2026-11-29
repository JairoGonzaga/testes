import pytest

from alvo import sum_to_n


# R1 — sum_to_n soma os números de 1 até n (exemplos da docstring)

def test_r1_exemplo_n30_retorna_465():
    assert sum_to_n(30) == 465


def test_r1_exemplo_n100_retorna_5050():
    assert sum_to_n(100) == 5050


def test_r1_exemplo_n5_retorna_15():
    assert sum_to_n(5) == 15


def test_r1_exemplo_n10_retorna_55():
    assert sum_to_n(10) == 55


def test_r1_exemplo_n1_retorna_1():
    assert sum_to_n(1) == 1


# R1 — valores-limite da regra: a soma começa em 1, então para n = 1 o
# resultado é 1 (menor entrada explicitamente definida pela docstring).

def test_r1_limite_inferior_soma_apenas_o_proprio_1():
    assert sum_to_n(1) == 1


# R1 — a soma cresce com n: para cada n, o resultado é a soma 1 + 2 + ... + n.
# Verificamos a propriedade a partir da definição, sem inventar valores fora
# dos exemplos quando a regra não os fixa explicitamente.

@pytest.mark.parametrize("n", [2, 3, 4, 6, 7, 20, 50])
def test_r1_resultado_igual_a_soma_de_1_ate_n(n):
    assert sum_to_n(n) == sum(range(1, n + 1))


@pytest.mark.parametrize("n", [2, 3, 4, 6, 7, 20, 50])
def test_r1_resultado_igual_a_formula_gauss(n):
    assert sum_to_n(n) == n * (n + 1) // 2
