"""Testes de regressão para sum_to_n.

Fixam o comportamento atual (correto e em produção) de sum_to_n:
soma dos inteiros de 1 até n, implementada como sum(range(n + 1)).

Observação sobre o código atual:
- Não há ramificações (if/else) nem laços explícitos; a função é uma
  expressão única. Por isso os caminhos relevantes são: n >= 1 (caso
  típico), n == 0 (limite inferior, range vazio -> 0), n < 0 (range
  vazio -> 0) e entradas não inteiras (comportamento do range/sum).
"""

import pytest

from alvo import sum_to_n


# R1 — Exemplos da docstring: soma de 1 até n

def test_r1_exemplo_docstring_n_30():
    assert sum_to_n(30) == 465


def test_r1_exemplo_docstring_n_100():
    assert sum_to_n(100) == 5050


def test_r1_exemplo_docstring_n_5():
    assert sum_to_n(5) == 15


def test_r1_exemplo_docstring_n_10():
    assert sum_to_n(10) == 55


def test_r1_exemplo_docstring_n_1():
    assert sum_to_n(1) == 1


# R1 — Valores-limite do domínio positivo

def test_r1_limite_inferior_n_1_retorna_1():
    # Menor entrada positiva: a soma é apenas o próprio 1.
    assert sum_to_n(1) == 1


def test_r1_limite_n_2_soma_dois_termos():
    assert sum_to_n(2) == 3


def test_r1_limite_n_3_soma_tres_termos():
    assert sum_to_n(3) == 6


def test_r1_n_grande_100_000():
    # Fórmula fechada n*(n+1)/2 para conferir a soma em faixa maior.
    n = 100_000
    assert sum_to_n(n) == n * (n + 1) // 2


def test_r1_fronteira_entre_potencias_de_dois():
    # Valores ao redor de 2**k para checar a sequência em torno de fronteiras.
    assert sum_to_n(127) == 127 * 128 // 2
    assert sum_to_n(128) == 128 * 129 // 2


# R1 — Valor zero (limite entre domínio positivo e nulo)

def test_r1_limite_zero_retorna_zero():
    # range(1) é vazio -> sum() == 0.
    assert sum_to_n(0) == 0


def test_r1_zero_e_menor_que_um_so_no_limite():
    # Garante a transição exata: 0 -> 0 e 1 -> 1.
    assert sum_to_n(0) == 0
    assert sum_to_n(1) == 1


# R1 — Valores negativos (range vazio -> 0)

def test_r1_negativo_menos_1_retorna_zero():
    assert sum_to_n(-1) == 0


def test_r1_negativo_menos_10_retorna_zero():
    assert sum_to_n(-10) == 0


def test_r1_negativo_grande_retorna_zero():
    assert sum_to_n(-1_000_000) == 0


# R1 — Entradas não inteiras (comportamento atual do range)

def test_r1_float_inteiro_levanta_type_error():
    # range() não aceita float, mesmo com valor inteiro: TypeError.
    with pytest.raises(TypeError):
        sum_to_n(5.0)


def test_r1_float_fracionario_levanta_type_error():
    with pytest.raises(TypeError):
        sum_to_n(5.5)


def test_r1_string_levanta_type_error():
    # n + 1 com str gera TypeError antes mesmo do range.
    with pytest.raises(TypeError):
        sum_to_n("10")


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_to_n(None)


def test_r1_lista_levanta_type_error():
    with pytest.raises(TypeError):
        sum_to_n([10])


# R1 — Tipo de retorno (int) para entradas válidas

def test_r1_retorno_e_int_para_entrada_valida():
    assert isinstance(sum_to_n(10), int)


def test_r1_retorno_e_int_para_zero():
    assert isinstance(sum_to_n(0), int)


def test_r1_retorno_e_int_para_negativo():
    assert isinstance(sum_to_n(-3), int)
