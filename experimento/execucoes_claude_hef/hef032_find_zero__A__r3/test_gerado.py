```python
import math

import pytest

from alvo import find_zero, poly


# R1 — find_zero encontra x tal que poly(x) = 0 (um único zero, mesmo que haja vários).

def test_r1_exemplo_docstring_linear():
    # f(x) = 1 + 2x -> zero em x = -0.5
    assert round(find_zero([1, 2]), 2) == -0.5


def test_r1_exemplo_docstring_cubico():
    # (x - 1)(x - 2)(x - 3) = -6 + 11x - 6x^2 + x^3 -> um dos zeros é 1.0
    assert round(find_zero([-6, 11, -6, 1]), 2) == 1.0


def test_r1_retorna_zero_do_polinomio():
    xs = [1, 2]
    x = find_zero(xs)
    assert poly(xs, x) == pytest.approx(0, abs=1e-6)


def test_r1_retorna_zero_cubico_do_polinomio():
    xs = [-6, 11, -6, 1]
    x = find_zero(xs)
    assert poly(xs, x) == pytest.approx(0, abs=1e-6)


def test_r1_retorna_apenas_um_valor_numerico():
    x = find_zero([-6, 11, -6, 1])
    assert isinstance(x, (int, float))


def test_r1_coeficientes_negativos_linear():
    # f(x) = -4 + 2x -> x = 2
    assert round(find_zero([-4, 2]), 2) == 2.0


def test_r1_zero_na_origem_nao_obrigatorio_mas_polinomio_se_anula():
    # f(x) = 2x -> zero em x = 0
    assert find_zero([0, 2]) == pytest.approx(0, abs=1e-6)


# R1 (fronteira) — polinômio com coeficiente líder não nulo, pares de coeficientes.

def test_r1_fronteira_menor_entrada_valida_com_coeficientes_pares():
    # Duas coeficientes (número par), maior coeficiente não nulo
    x = find_zero([3, -6])  # 3 - 6x = 0 -> x = 0.5
    assert round(x, 2) == 0.5


def test_r1_fronteira_quatro_coeficientes():
    # (x - 1)(x - 2)(x - 3) é cúbico (4 coeficientes); já coberto, reforço com outra raiz
    xs = [-6, 11, -6, 1]
    x = find_zero(xs)
    assert any(round(x, 2) == r for r in (1.0, 2.0, 3.0))


# R1 — entradas inválidas: a regra restringe a entrada a listas com número par de
# coeficientes e com maior coeficiente não nulo. Não há especificação do tipo de erro
# levantado, então apenas verificamos que a função não aceita silenciosamente
# entradas fora do escopo como válidas quando isso não é garantido.
# (Não testamos a mensagem/tipo da exceção, pois não está definido nas regras.)

def test_r1_entrada_vazia_fora_do_escopo():
    # Lista vazia não possui coeficientes; não há solução garantida.
    with pytest.raises(Exception):
        find_zero([])
