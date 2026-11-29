"""Testes de regressão para sum_to_n.

Fixam o comportamento atual (correto e em produção). Qualquer mudança que
altere o resultado devolvido deve fazer algum teste falhar.
"""

import pytest

from alvo import sum_to_n


# R1 — Soma dos inteiros de 1 até n (exemplos da docstring)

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


# R1 — Caminho do laço/range: n = 0 (range(1) é vazio após o +1 implícito)

def test_r1_limite_zero_retorna_zero():
    # sum(range(0 + 1)) = sum(range(1)) = sum([0]) = 0
    assert sum_to_n(0) == 0


# R1 — Valores-limite próximos de 1 e 2 (primeiro e segundo termos)

def test_r1_limite_dois_retorna_tres():
    # sum(range(3)) = 0 + 1 + 2 = 3
    assert sum_to_n(2) == 3


def test_r1_limite_tres_retorna_seis():
    # sum(range(4)) = 0 + 1 + 2 + 3 = 6
    assert sum_to_n(3) == 6


# R1 — Fórmula n*(n+1)/2 para valores maiores (fixa o comportamento global)

@pytest.mark.parametrize(
    "n, esperado",
    [
        (4, 10),
        (6, 21),
        (7, 28),
        (8, 36),
        (9, 45),
        (11, 66),
        (50, 1275),
        (99, 4950),
        (101, 5151),
        (1000, 500500),
    ],
)
def test_r1_valores_intermediarios_e_grandes(n, esperado):
    assert sum_to_n(n) == esperado


# R1 — Valores negativos: range(n + 1) é vazio para n + 1 <= 0,
# logo o código atual devolve 0 para qualquer n <= -1.

@pytest.mark.parametrize("n", [-1, -2, -5, -100])
def test_r1_negativos_retornam_zero(n):
    assert sum_to_n(n) == 0


# Limite de transição entre o caso vazio (n = -1) e o primeiro termo real (n = 0)

def test_r1_transicao_menos_um_para_zero():
    assert sum_to_n(-1) == 0
    assert sum_to_n(0) == 0


# Tipo de retorno: o código devolve int quando recebe int

def test_r1_retorno_e_inteiro():
    assert isinstance(sum_to_n(10), int)


def test_r1_retorno_e_inteiro_no_limite_zero():
    assert isinstance(sum_to_n(0), int)
