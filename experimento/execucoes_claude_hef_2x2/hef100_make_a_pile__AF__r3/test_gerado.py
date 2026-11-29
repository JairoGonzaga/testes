import pytest
from alvo import make_a_pile


# R1 — Primeiro nível tem n pedras; cada nível seguinte é o próximo ímpar
# (se n é ímpar) ou o próximo par (se n é par). Retorna lista com n elementos.

def test_r1_exemplo_da_docstring_n3():
    # Exemplo fornecido na especificação: n ímpar -> sequência de ímpares.
    assert make_a_pile(3) == [3, 5, 7]


def test_r1_n_impar_primeiro_nivel_tem_n_pedras():
    resultado = make_a_pile(5)
    assert resultado[0] == 5


def test_r1_n_impar_sequencia_de_impares_passo_2():
    # n ímpar: cada nível é o próximo ímpar, ou seja, +2 em relação ao anterior.
    assert make_a_pile(5) == [5, 7, 9, 11, 13]


def test_r1_n_par_primeiro_nivel_tem_n_pedras():
    resultado = make_a_pile(4)
    assert resultado[0] == 4


def test_r1_n_par_sequencia_de_pares_passo_2():
    # n par: cada nível é o próximo par, ou seja, +2 em relação ao anterior.
    assert make_a_pile(4) == [4, 6, 8, 10]


def test_r1_tamanho_da_lista_igual_a_n():
    # A lista deve ter exatamente n elementos (um por nível).
    for n in range(1, 10):
        assert len(make_a_pile(n)) == n


def test_r1_valor_limite_n1():
    # Fronteira inferior de inteiro positivo: um único nível com n pedras.
    assert make_a_pile(1) == [1]


def test_r1_valor_limite_n2():
    # Menor número par positivo: primeiro nível 2, próximo par 4.
    assert make_a_pile(2) == [2, 4]


def test_r1_elemento_no_indice_i_representa_nivel_i_mais_1():
    # Índice i da lista corresponde ao nível (i+1); verifica a progressão de cada posição.
    n = 6
    resultado = make_a_pile(n)
    for i, pedras in enumerate(resultado):
        esperado = n + 2 * i
        assert pedras == esperado
