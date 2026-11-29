import pytest
from alvo import make_a_pile


# R1 — Primeiro nível tem n pedras; cada nível seguinte soma 2 (progressão de passo 2).
# Para n ímpar, os níveis são ímpares consecutivos; para n par, pares consecutivos.


def test_r1_exemplo_da_docstring_n3():
    assert make_a_pile(3) == [3, 5, 7]


def test_r1_n1_um_unico_nivel():
    # Valor-limite inferior: um único nível com n pedras.
    assert make_a_pile(1) == [1]


def test_r1_n2_par_dois_niveis():
    assert make_a_pile(2) == [2, 4]


def test_r1_n4_par_quatro_niveis():
    assert make_a_pile(4) == [4, 6, 8, 10]


def test_r1_n5_impar_cinco_niveis():
    assert make_a_pile(5) == [5, 7, 9, 11, 13]


def test_r1_n6_par_seis_niveis():
    assert make_a_pile(6) == [6, 8, 10, 12, 14, 16]


def test_r1_primeiro_nivel_sempre_igual_a_n():
    for n in range(1, 20):
        assert make_a_pile(n)[0] == n


def test_r1_tamanho_da_lista_igual_a_n():
    for n in range(1, 20):
        assert len(make_a_pile(n)) == n


def test_r1_passo_entre_niveis_e_dois():
    for n in range(1, 20):
        pile = make_a_pile(n)
        for i in range(1, len(pile)):
            assert pile[i] - pile[i - 1] == 2


def test_r1_paridade_do_nivel_acompanha_paridade_de_n():
    # Níveis ímpares se n é ímpar; pares se n é par.
    for n in range(1, 20):
        pile = make_a_pile(n)
        expected_parity = n % 2
        assert all(x % 2 == expected_parity for x in pile)


def test_r1_ultimo_nivel_formula_n_mais_2_n_menos_1():
    # Valor-limite do índice final: n + 2*(n-1).
    for n in range(1, 20):
        assert make_a_pile(n)[-1] == n + 2 * (n - 1)


def test_r1_retorno_e_lista():
    assert isinstance(make_a_pile(3), list)


def test_r1_elementos_sao_inteiros():
    assert all(isinstance(x, int) for x in make_a_pile(7))


def test_r1_n0_retorna_lista_vazia():
    # Entrada fora do domínio (inteiro positivo): o código devolve lista vazia.
    assert make_a_pile(0) == []


def test_r1_n_negativo_retorna_lista_vazia():
    # Entrada fora do domínio: range(negativo) é vazio, logo lista vazia.
    assert make_a_pile(-3) == []


def test_r1_chamadas_repetidas_sao_deterministicas():
    assert make_a_pile(5) == make_a_pile(5)
