"""Testes de regressão para fib (HumanEval/55 / HumanEvalFix Python/55).

Fixam o comportamento atual do código em produção:
- fib(0) == 0
- fib(1) == 1
- fib(n) == fib(n-1) + fib(n-2) para n >= 2 (recursão)
"""

import pytest

from alvo import fib


# ---------------------------------------------------------------------------
# R1 — Comportamento descrito na docstring (exemplos explícitos)
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_fib_10_retorna_55():
    assert fib(10) == 55


def test_r1_docstring_exemplo_fib_1_retorna_1():
    assert fib(1) == 1


def test_r1_docstring_exemplo_fib_8_retorna_21():
    assert fib(8) == 21


# ---------------------------------------------------------------------------
# R1 — Caminho `if n == 0` (ramo verdadeiro) e valores-limite
# ---------------------------------------------------------------------------

def test_r1_caminho_if_n_igual_0_retorna_0():
    assert fib(0) == 0


def test_r1_limite_n_0_retorna_0_e_nao_1():
    # Limite inferior: garante que o ramo n == 0 é o que decide o resultado.
    assert fib(0) != 1


# ---------------------------------------------------------------------------
# R1 — Caminho `if n == 1` (ramo verdadeiro) e valores-limite ao redor de 1
# ---------------------------------------------------------------------------

def test_r1_caminho_if_n_igual_1_retorna_1():
    assert fib(1) == 1


def test_r1_limite_n_1_nao_entra_na_recursao():
    # n == 1 deve retornar diretamente 1 (não 0).
    assert fib(1) != 0


def test_r1_limite_n_logo_acima_de_1_entra_na_recursao():
    # n == 2 não satisfaz nenhum dos ifs e usa a recursão:
    # fib(1) + fib(0) == 1 + 0 == 1
    assert fib(2) == 1


# ---------------------------------------------------------------------------
# R1 — Caminho de recursão `return fib(n-1) + fib(n-2)` (n >= 2)
# ---------------------------------------------------------------------------

def test_r1_recursao_n_3_retorna_2():
    # fib(2) + fib(1) == 1 + 1 == 2
    assert fib(3) == 2


def test_r1_recursao_n_4_retorna_3():
    # fib(3) + fib(2) == 2 + 1 == 3
    assert fib(4) == 3


def test_r1_recursao_n_5_retorna_5():
    assert fib(5) == 5


def test_r1_recursao_n_6_retorna_8():
    assert fib(6) == 8


def test_r1_recursao_n_7_retorna_13():
    assert fib(7) == 13


def test_r1_recursao_n_9_retorna_34():
    assert fib(9) == 34


def test_r1_recursao_n_10_retorna_55_consistente_com_docstring():
    assert fib(10) == 55


def test_r1_recursao_n_15_retorna_610():
    assert fib(15) == 610


def test_r1_recursao_n_20_retorna_6765():
    assert fib(20) == 6765


# ---------------------------------------------------------------------------
# R1 — Relação de recorrência válida em toda a faixa (fixa o comportamento
# da linha `return fib(n - 1) + fib(n - 2)`)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", range(2, 16))
def test_r1_recorrencia_fib_n_igual_soma_dos_dois_anteriores(n):
    assert fib(n) == fib(n - 1) + fib(n - 2)


# ---------------------------------------------------------------------------
# R1 — Sequência completa dos primeiros termos (fixa todos os ramos juntos)
# ---------------------------------------------------------------------------

def test_r1_sequencia_inicial_completa():
    esperado = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    assert [fib(n) for n in range(11)] == esperado


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / fora do domínio
# O código atual não valida entrada. Para n negativo, a recursão não converge
# (não há caso base para n < 0) e termina com RecursionError. Fixamos esse
# comportamento atual.
# ---------------------------------------------------------------------------

def test_r1_entrada_negativa_levanta_recursion_error():
    with pytest.raises(RecursionError):
        fib(-1)


# ---------------------------------------------------------------------------
# R1 — Tipos de entrada: o código atual aceita bool (subclasse de int)
# e trata True como 1 e False como 0.
# ---------------------------------------------------------------------------

def test_r1_bool_true_comporta_se_como_1():
    assert fib(True) == 1


def test_r1_bool_false_comporta_se_como_0():
    assert fib(False) == 0
