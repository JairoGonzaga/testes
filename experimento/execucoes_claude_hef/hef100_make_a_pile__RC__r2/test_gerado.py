import pytest

from alvo import make_a_pile


# R1 — Primeiro nível tem exatamente n pedras e a sequência segue
# incrementos de 2 (próximo ímpar se n for ímpar, próximo par se n for par).


def test_r1_exemplo_da_docstring_n3():
    assert make_a_pile(3) == [3, 5, 7]


def test_r1_n1_um_unico_nivel():
    # Valor-limite inferior: apenas um nível, com n pedras.
    assert make_a_pile(1) == [1]


def test_r1_n2_caso_par_pequeno():
    assert make_a_pile(2) == [2, 4]


def test_r1_n4_caso_par():
    assert make_a_pile(4) == [4, 6, 8, 10]


def test_r1_n5_caso_impar():
    assert make_a_pile(5) == [5, 7, 9, 11, 13]


def test_r1_n6_caso_par_maior():
    assert make_a_pile(6) == [6, 8, 10, 12, 14, 16]


def test_r1_n10_valor_maior():
    assert make_a_pile(10) == [10, 12, 14, 16, 18, 20, 22, 24, 26, 28]


def test_r1_n7_impar_maior():
    assert make_a_pile(7) == [7, 9, 11, 13, 15, 17, 19]


def test_r1_primeiro_nivel_sempre_igual_a_n():
    # Propriedade: o primeiro elemento é sempre n (para entradas válidas).
    for n in range(1, 30):
        assert make_a_pile(n)[0] == n


def test_r1_tamanho_da_lista_igual_a_n():
    # Propriedade: a lista tem exatamente n níveis.
    for n in range(1, 30):
        assert len(make_a_pile(n)) == n


def test_r1_passo_constante_de_dois():
    # Propriedade: cada nível é o anterior + 2.
    for n in range(1, 30):
        result = make_a_pile(n)
        for i in range(1, len(result)):
            assert result[i] - result[i - 1] == 2


def test_r1_paridade_preservada_pelo_passo():
    # Para n ímpar, todos os níveis são ímpares; para n par, todos são pares.
    for n in range(1, 30):
        result = make_a_pile(n)
        if n % 2 == 1:
            assert all(x % 2 == 1 for x in result)
        else:
            assert all(x % 2 == 0 for x in result)


def test_r1_retorna_lista():
    assert isinstance(make_a_pile(3), list)


def test_r1_elementos_sao_inteiros():
    assert all(isinstance(x, int) for x in make_a_pile(5))


# Entradas de borda: n = 0 e negativos. O código atual retorna lista vazia
# para n <= 0, pois range(n) é vazio. A especificação não define esses casos,
# mas o comportamento atual é fixado aqui.


def test_r1_n0_retorna_lista_vazia():
    assert make_a_pile(0) == []


def test_r1_n_negativo_retorna_lista_vazia():
    assert make_a_pile(-1) == []


def test_r1_n_negativo_grande_retorna_lista_vazia():
    assert make_a_pile(-10) == []
