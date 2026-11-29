"""Testes de regressão para fib (HumanEval/55 / HumanEvalFix Python/55).

Fixam o comportamento atual do código em produção.
"""
import pytest

from alvo import fib


# ---------------------------------------------------------------------------
# R1 — Retorna o n-ésimo número de Fibonacci (exemplos da docstring)
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_fib_10_retorna_55():
    assert fib(10) == 55


def test_r1_docstring_exemplo_fib_1_retorna_1():
    assert fib(1) == 1


def test_r1_docstring_exemplo_fib_8_retorna_21():
    assert fib(8) == 21


# ---------------------------------------------------------------------------
# R1 — Caminho base: if n == 0 (retorno 0)
# ---------------------------------------------------------------------------

def test_r1_caminho_base_if_n_igual_0_retorna_0():
    assert fib(0) == 0


def test_r1_limite_inferior_n_0_nao_e_1():
    # Garante que o ramo n == 0 é distinto do ramo n == 1
    assert fib(0) != fib(1)


# ---------------------------------------------------------------------------
# R1 — Caminho base: if n == 1 (retorno 1)
# ---------------------------------------------------------------------------

def test_r1_caminho_base_if_n_igual_1_retorna_1():
    assert fib(1) == 1


def test_r1_limite_n_1_logo_apos_o_caso_base_0():
    # n == 1 é o primeiro valor que NÃO cai no ramo n == 0
    assert fib(1) == 1
    assert fib(2) == 1


# ---------------------------------------------------------------------------
# R1 — Caminho recursivo: return fib(n-1) + fib(n-2) (n >= 2)
# ---------------------------------------------------------------------------

def test_r1_recursivo_n_igual_2_primeiro_caso_recursivo():
    assert fib(2) == 1


def test_r1_recursivo_n_igual_3():
    assert fib(3) == 2


def test_r1_recursivo_n_igual_4():
    assert fib(4) == 3


def test_r1_recursivo_n_igual_5():
    assert fib(5) == 5


def test_r1_recursivo_n_igual_6():
    assert fib(6) == 8


def test_r1_recursivo_n_igual_7():
    assert fib(7) == 13


def test_r1_recursivo_n_igual_9():
    assert fib(9) == 34


def test_r1_recursivo_n_igual_11():
    assert fib(11) == 89


def test_r1_recursivo_n_igual_12():
    assert fib(12) == 144


def test_r1_recursivo_n_igual_15():
    assert fib(15) == 610


def test_r1_recursivo_n_igual_20():
    assert fib(20) == 6765


def test_r1_sequencia_inicial_completa():
    esperado = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    assert [fib(i) for i in range(len(esperado))] == esperado


def test_r1_relacao_de_recorrencia_se_mantem():
    # fib(n) == fib(n-1) + fib(n-2) para n >= 2 (propriedade do comportamento atual)
    for n in range(2, 15):
        assert fib(n) == fib(n - 1) + fib(n - 2)


def test_r1_sequencia_crescente_a_partir_de_n_igual_2():
    valores = [fib(n) for n in range(2, 12)]
    assert all(b >= a for a, b in zip(valores, valores[1:]))


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / fora do domínio
# (o código não valida entrada: n negativo causa recursão infinita,
#  portanto fixamos o comportamento de erro observado)
# ---------------------------------------------------------------------------

def test_r1_entrada_negativa_levanta_recursion_error():
    with pytest.raises(RecursionError):
        fib(-1)


def test_r1_entrada_negativa_grande_levanta_recursion_error():
    with pytest.raises(RecursionError):
        fib(-10)


def test_r1_entrada_nao_inteira_float_levanta_recursion_error():
    # 2.5 nunca atinge 0 nem 1 por subtração, recursão não termina
    with pytest.raises(RecursionError):
        fib(2.5)
