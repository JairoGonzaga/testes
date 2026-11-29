import pytest
from alvo import make_a_pile


# R1 — Primeiro nível tem exatamente n pedras; a sequência segue passo 2
# (ímpar para n ímpar, par para n par), ou seja, n + 2*i.


def test_r1_exemplo_da_docstring_n3():
    assert make_a_pile(3) == [3, 5, 7]


def test_r1_n1_um_unico_nivel():
    assert make_a_pile(1) == [1]


def test_r1_n2_nivel_par():
    assert make_a_pile(2) == [2, 4]


def test_r1_n4_nivel_par_multiplos_niveis():
    assert make_a_pile(4) == [4, 6, 8, 10]


def test_r1_n5_nivel_impar_multiplos_niveis():
    assert make_a_pile(5) == [5, 7, 9, 11, 13]


def test_r1_n6_par_limite_de_paridade():
    assert make_a_pile(6) == [6, 8, 10, 12, 14, 16]


def test_r1_n7_impar_limite_de_paridade():
    assert make_a_pile(7) == [7, 9, 11, 13, 15, 17, 19]


def test_r1_primeiro_elemento_sempre_igual_a_n():
    for n in range(1, 30):
        assert make_a_pile(n)[0] == n


def test_r1_tamanho_do_resultado_igual_a_n():
    for n in range(1, 30):
        assert len(make_a_pile(n)) == n


def test_r1_passo_entre_niveis_e_sempre_dois():
    for n in range(1, 30):
        result = make_a_pile(n)
        diffs = [result[i + 1] - result[i] for i in range(len(result) - 1)]
        assert all(d == 2 for d in diffs)


def test_r1_resultado_e_lista():
    assert isinstance(make_a_pile(3), list)


def test_r1_niveis_todos_mesma_paridade_de_n():
    for n in range(1, 30):
        assert all(x % 2 == n % 2 for x in make_a_pile(n))


def test_r1_n_grande_valor_de_fronteira_do_laco():
    n = 100
    result = make_a_pile(n)
    assert len(result) == 100
    assert result[0] == 100
    assert result[-1] == 100 + 2 * 99


def test_r1_n_zero_retorna_lista_vazia():
    # Caminho do laço com range(0): nenhuma iteração.
    assert make_a_pile(0) == []


def test_r1_n_negativo_retorna_lista_vazia():
    # range(n) com n < 0 não produz iterações.
    assert make_a_pile(-1) == []
    assert make_a_pile(-5) == []
