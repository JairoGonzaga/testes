"""Testes de regressão para fib (HumanEval/55, HumanEvalFix Python/55).

Fixam o comportamento atual do código em produção.
"""
import pytest

from alvo import fib


# R1 — Caminho base n == 0 (if n == 0: return 0)

def test_r1_caminho_base_zero_retorna_zero():
    assert fib(0) == 0


def test_r1_zero_e_limite_inferior_do_caminho_base():
    # Garante que o if n == 0 não é confundido com n == 1
    assert fib(0) != fib(1)


# R1 — Caminho base n == 1 (if n == 1: return 1)

def test_r1_caminho_base_um_retorna_um():
    assert fib(1) == 1


def test_r1_um_e_limite_do_caminho_base():
    # Valor logo após o caminho base n == 0
    assert fib(1) == 1 and fib(0) == 0


# R1 — Caminho recursivo (n >= 2: fib(n-1) + fib(n-2))

def test_r1_primeiro_caso_recursivo_dois():
    assert fib(2) == 1


def test_r1_caso_recursivo_tres():
    assert fib(3) == 2


def test_r1_caso_recursivo_oito_docstring():
    assert fib(8) == 21


def test_r1_caso_recursivo_dez_docstring():
    assert fib(10) == 55


def test_r1_recorrencia_fib_n_igual_soma_dos_dois_anteriores():
    # Verifica a relação de recorrência para uma faixa de valores
    for n in range(2, 15):
        assert fib(n) == fib(n - 1) + fib(n - 2)


def test_r1_sequencia_completa_de_zero_a_quinze():
    esperado = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610]
    assert [fib(n) for n in range(16)] == esperado


def test_r1_valor_maior_recursivo():
    assert fib(20) == 6765


# R1 — Entradas negativas (código atual não as trata explicitamente)
# Para n < 0 não há if que case; a recursão não termina e estoura o limite
# de recursão do Python (RecursionError). Este comportamento é fixado.

def test_r1_entrada_negativa_levanta_recursion_error():
    with pytest.raises(RecursionError):
        fib(-1)


def test_r1_entrada_negativa_maior_levanta_recursion_error():
    with pytest.raises(RecursionError):
        fib(-5)


# R1 — Tipo de retorno (inteiro)

def test_r1_retorno_e_inteiro():
    assert isinstance(fib(10), int)
    assert isinstance(fib(0), int)
    assert isinstance(fib(1), int)
