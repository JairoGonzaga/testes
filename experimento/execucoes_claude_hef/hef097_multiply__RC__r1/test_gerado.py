"""Testes de regressão para multiply.

Fixam o comportamento atual: retorna o produto dos dígitos das unidades
de a e b, usando abs(a % 10) * abs(b % 10).
"""

import pytest

from alvo import multiply


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_148_412_retorna_16():
    assert multiply(148, 412) == 16


def test_r1_exemplo_19_28_retorna_72():
    assert multiply(19, 28) == 72


def test_r1_exemplo_2020_1851_retorna_0():
    assert multiply(2020, 1851) == 0


def test_r1_exemplo_14_menos15_retorna_20():
    assert multiply(14, -15) == 20


# ---------------------------------------------------------------------------
# R1 — Caminhos e valores-limite do código (abs, % 10)
# ---------------------------------------------------------------------------



# ---------------------------------------------------------------------------
# R1 — Simetria e produto das unidades (comportamento atual)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("a, b", [(3, 7), (148, 412), (-14, 25), (0, 9)])
def test_r1_resultado_e_simetrico(a, b):
    assert multiply(a, b) == multiply(b, a)


@pytest.mark.parametrize("a, b", [(3, 7), (-14, 25), (1234, -5678)])
def test_r1_depende_apenas_dos_digitos_das_unidades(a, b):
    assert multiply(a, b) == multiply(a % 10 + 10, b % 10 + 20)


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (o código não as valida; fixa o comportamento)
# ---------------------------------------------------------------------------



def test_r1_entrada_bool_tratada_como_inteiro():
    assert multiply(True, True) == 1
    assert multiply(False, 9) == 0


@pytest.mark.parametrize("a, b", [(None, 2), (2, None), ("3", 2), (2, "3")])
def test_r1_entrada_nao_numerica_levanta_typeerror(a, b):
    with pytest.raises(TypeError):
        multiply(a, b)
