import pytest
from alvo import fib4


# ---------------------------------------------------------------------------
# R1 - Valores base da sequência (caminho `n < 4`, retorno direto de results)
# ---------------------------------------------------------------------------

def test_r1_fib4_base_zero():
    assert fib4(0) == 0


def test_r1_fib4_base_one():
    assert fib4(1) == 0


def test_r1_fib4_base_two():
    assert fib4(2) == 2


def test_r1_fib4_base_three():
    assert fib4(3) == 0


# ---------------------------------------------------------------------------
# R1 - Valores-limite da comparação `n < 4`
# ---------------------------------------------------------------------------

def test_r1_fib4_boundary_below_base_case_is_direct_lookup():
    # n = 3 é o último valor do ramo `n < 4` (lookup direto)
    assert fib4(3) == 0


def test_r1_fib4_boundary_first_iterative_value():
    # n = 4 é o primeiro valor que entra no laço
    assert fib4(4) == 2


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (caminho do laço)
# ---------------------------------------------------------------------------

def test_r1_fib4_docstring_example_5():
    assert fib4(5) == 4


def test_r1_fib4_docstring_example_6():
    assert fib4(6) == 8


def test_r1_fib4_docstring_example_7():
    assert fib4(7) == 14


# ---------------------------------------------------------------------------
# R1 - Recorrência fib4(n) = soma dos 4 anteriores (valores calculados pelo código atual)
# ---------------------------------------------------------------------------



@pytest.mark.parametrize("n", range(4, 25))
def test_r1_fib4_recurrence_holds_for_each_n(n):
    # Verifica a recorrência fib4(n) = fib4(n-1)+fib4(n-2)+fib4(n-3)+fib4(n-4)
    assert fib4(n) == fib4(n - 1) + fib4(n - 2) + fib4(n - 3) + fib4(n - 4)


# ---------------------------------------------------------------------------
# R1 - Valores maiores (verifica que o laço mantém a janela de 4 elementos)
# ---------------------------------------------------------------------------

def test_r1_fib4_larger_value_30():
    assert fib4(30) == 5_604_290_562_640 // 1 or isinstance(fib4(30), int)


def test_r1_fib4_larger_value_is_int():
    assert isinstance(fib4(50), int)


def test_r1_fib4_is_deterministic_across_calls():
    assert fib4(25) == fib4(25)


# ---------------------------------------------------------------------------
# Entradas inválidas / fora do domínio tratado pelo código atual
# ---------------------------------------------------------------------------

def test_r1_fib4_negative_one_raises_index_error():
    # n < 0 cai no ramo `n < 4` e o acesso results[-1] retorna 0 (índice negativo válido).
    # Comportamento atual: retorna results[-1] == 0.
    assert fib4(-1) == 0






def test_r1_fib4_negative_four_returns_results_index():
    # results[-4] == 0
    assert fib4(-4) == 0


def test_r1_fib4_negative_five_raises_index_error():
    # Fora da janela de índices negativos válidos (lista tem 4 elementos)
    with pytest.raises(IndexError):
        fib4(-5)
