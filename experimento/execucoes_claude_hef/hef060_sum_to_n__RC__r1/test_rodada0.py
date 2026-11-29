"""Testes de regressão para sum_to_n (HumanEval/60).

Fixam o comportamento atual: soma 0 + 1 + ... + n via sum(range(n + 1)).
"""

import pytest

from alvo import sum_to_n


# R1 — Exemplos da docstring (valores documentados)

def test_r1_exemplo_docstring_30():
    assert sum_to_n(30) == 465


def test_r1_exemplo_docstring_100():
    assert sum_to_n(100) == 5050


def test_r1_exemplo_docstring_5():
    assert sum_to_n(5) == 15


def test_r1_exemplo_docstring_10():
    assert sum_to_n(10) == 55


def test_r1_exemplo_docstring_1():
    assert sum_to_n(1) == 1


# R1 — Valores-limite e casos de borda

def test_r1_limite_zero_retorna_zero():
    # range(1) = [0], soma = 0
    assert sum_to_n(0) == 0


def test_r1_limite_dois():
    # 1 + 2 = 3
    assert sum_to_n(2) == 3


def test_r1_limite_um_acima_do_limite_inferior_de_1():
    # Compara n=1 e n=2 para garantir o crescimento no limite
    assert sum_to_n(2) - sum_to_n(1) == 2


def test_r1_limite_zero_e_um_diferem_por_um():
    assert sum_to_n(1) - sum_to_n(0) == 1


def test_r1_grande_valor_1000():
    assert sum_to_n(1000) == 500500


def test_r1_grande_valor_10000():
    assert sum_to_n(10000) == 50005000


# R1 — Propriedade da fórmula de Gauss: n * (n + 1) / 2

@pytest.mark.parametrize("n", [0, 1, 2, 3, 7, 13, 50, 99, 256])
def test_r1_formula_gauss(n):
    assert sum_to_n(n) == n * (n + 1) // 2


# R1 — Entradas negativas (o código atual retorna 0, pois range(n + 1) fica vazio)

@pytest.mark.parametrize("n", [-1, -2, -10, -100])
def test_r1_entrada_negativa_retorna_zero(n):
    assert sum_to_n(n) == 0


def test_r1_limite_menos_um_retorna_zero():
    # range(0) é vazio, soma = 0
    assert sum_to_n(-1) == 0


def test_r1_limite_menos_um_nao_equivale_a_um():
    assert sum_to_n(-1) != sum_to_n(1)


# R1 — Tipo de retorno (inteiro, conforme a implementação)

@pytest.mark.parametrize("n", [0, 1, 5, 30])
def test_r1_retorno_e_inteiro(n):
    assert isinstance(sum_to_n(n), int)


# R1 — Entradas inválidas de tipo (o código atual levanta TypeError)

@pytest.mark.parametrize("n", [1.5, 2.0, "10", None, [3]])
def test_r1_entrada_tipo_invalido_levanta_type_error(n):
    with pytest.raises(TypeError):
        sum_to_n(n)


def test_r1_entrada_bool_true_comporta_se_como_inteiro():
    # bool é subclasse de int; True + 1 = 2, range(2) = [0, 1], soma = 1
    assert sum_to_n(True) == 1


def test_r1_entrada_bool_false_retorna_zero():
    assert sum_to_n(False) == 0
