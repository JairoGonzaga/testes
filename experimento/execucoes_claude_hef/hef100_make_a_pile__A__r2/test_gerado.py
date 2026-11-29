import pytest
from alvo import make_a_pile


# R1 — Primeiro nível tem n pedras; cada próximo nível segue o próximo ímpar
# (n ímpar) ou o próximo par (n par). Retorna lista com n elementos.

def test_r1_exemplo_da_docstring_n_impar():
    # Exemplo explícito da especificação: make_a_pile(3) == [3, 5, 7]
    assert make_a_pile(3) == [3, 5, 7]


def test_r1_n_par_usa_proximos_pares():
    # n par: primeiro nível = n, depois os próximos pares (n+2, n+4, ...)
    assert make_a_pile(4) == [4, 6, 8, 10]


def test_r1_n_impar_usa_proximos_impares():
    # n ímpar: primeiro nível = n, depois os próximos ímpares (n+2, n+4, ...)
    assert make_a_pile(5) == [5, 7, 9, 11, 13]


def test_r1_primeiro_nivel_sempre_igual_a_n():
    # O primeiro nível tem exatamente n pedras, para par e ímpar
    assert make_a_pile(3)[0] == 3
    assert make_a_pile(6)[0] == 6


def test_r1_tamanho_da_lista_igual_a_n():
    # A lista deve ter n elementos (um por nível)
    assert len(make_a_pile(7)) == 7
    assert len(make_a_pile(2)) == 2


def test_r1_menor_entrada_positiva_n_igual_a_1():
    # Valor-limite: n = 1 (menor inteiro positivo, ímpar) -> um único nível
    assert make_a_pile(1) == [1]


def test_r1_menor_entrada_par_n_igual_a_2():
    # Valor-limite: n = 2 (menor par positivo) -> [2, 4]
    assert make_a_pile(2) == [2, 4]


def test_r1_retorna_lista():
    # A saída deve ser uma lista
    assert isinstance(make_a_pile(4), list)


def test_r1_elementos_sao_inteiros():
    # Cada elemento representa uma quantidade de pedras (inteiro)
    assert all(isinstance(x, int) for x in make_a_pile(5))
