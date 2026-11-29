"""Testes de regressão para fib (HumanEval/55 / HumanEvalFix Python/55).

Fixam o comportamento atual do código em produção.
"""
import pytest

from alvo import fib


# R1 — Comportamento descrito na docstring

def test_r1_docstring_exemplo_fib_10():
    assert fib(10) == 55


def test_r1_docstring_exemplo_fib_1():
    assert fib(1) == 1


def test_r1_docstring_exemplo_fib_8():
    assert fib(8) == 21


# Caminho: if n == 0 (valor-limite inferior; ramo verdadeiro)

def test_r1_caminho_n_igual_a_zero_retorna_zero():
    assert fib(0) == 0


# Caminho: if n == 1 (ramo verdadeiro)

def test_r1_caminho_n_igual_a_um_retorna_um():
    assert fib(1) == 1


# Caminho: retorno recursivo fib(n-1) + fib(n-2) (ramo falso dos ifs)

def test_r1_caminho_recursivo_n_igual_a_dois():
    assert fib(2) == 1


def test_r1_caminho_recursivo_n_igual_a_tres():
    assert fib(3) == 2


def test_r1_caminho_recursivo_n_igual_a_cinco():
    assert fib(5) == 5


def test_r1_caminho_recursivo_n_igual_a_seis():
    assert fib(6) == 8


def test_r1_caminho_recursivo_n_igual_a_sete():
    assert fib(7) == 13


def test_r1_caminho_recursivo_n_igual_a_nove():
    assert fib(9) == 34


def test_r1_caminho_recursivo_n_igual_a_doze():
    assert fib(12) == 144


# Valores-limite em torno das comparações (0, 1, 2)

@pytest.mark.parametrize(
    "n, esperado",
    [
        (0, 0),
        (1, 1),
        (2, 1),
    ],
)
def test_r1_valores_limite_das_comparacoes(n, esperado):
    assert fib(n) == esperado


# Sequência completa dos primeiros termos (fixa o comportamento global)

def test_r1_sequencia_dos_primeiros_termos():
    esperado = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    assert [fib(n) for n in range(len(esperado))] == esperado


# Entradas inválidas / fora do domínio
# O código atual não valida entrada: para n negativo a recursão não
# converge e levanta RecursionError. Fixamos esse comportamento.

@pytest.mark.parametrize("n", [-1, -2])
def test_r1_entrada_negativa_levanta_recursion_error(n):
    with pytest.raises(RecursionError):
        fib(n)
