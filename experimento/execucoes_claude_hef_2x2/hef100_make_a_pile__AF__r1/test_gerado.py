import pytest
from alvo import make_a_pile


# R1 — Primeiro nível tem n pedras; cada nível seguinte é o próximo número
# do mesmo parir (ímpar se n é ímpar, par se n é par), somando 2 a cada nível.

def test_r1_exemplo_da_docstring_n3():
    # Exemplo explícito da especificação: n ímpar.
    assert make_a_pile(3) == [3, 5, 7]


def test_r1_n_impar_sequencia_de_impares():
    # n ímpar: níveis são os ímpares consecutivos a partir de n.
    assert make_a_pile(5) == [5, 7, 9, 11, 13]


def test_r1_n_par_sequencia_de_pares():
    # n par: níveis são os pares consecutivos a partir de n.
    assert make_a_pile(4) == [4, 6, 8, 10]


def test_r1_primeiro_nivel_tem_n_pedras_quando_impar():
    resultado = make_a_pile(7)
    assert resultado[0] == 7


def test_r1_primeiro_nivel_tem_n_pedras_quando_par():
    resultado = make_a_pile(6)
    assert resultado[0] == 6


def test_r1_quantidade_de_niveis_igual_a_n_impar():
    assert len(make_a_pile(9)) == 9


def test_r1_quantidade_de_niveis_igual_a_n_par():
    assert len(make_a_pile(8)) == 8


def test_r1_retorna_lista():
    assert isinstance(make_a_pile(3), list)


# Valores-limite da regra R1 (menor entrada positiva).

def test_r1_limite_n1_retorna_um_nivel():
    # n = 1 (menor inteiro positivo, ímpar): um único nível com 1 pedra.
    assert make_a_pile(1) == [1]


def test_r1_limite_n2_retorna_dois_niveis():
    # n = 2 (menor par positivo): dois níveis, 2 e 4.
    assert make_a_pile(2) == [2, 4]


# R1 — Cada elemento de índice i representa o nível (i+1): verificação de
# que o índice está deslocado corretamente em relação à contagem de níveis.

def test_r1_indice_i_representa_nivel_i_mais_1():
    resultado = make_a_pile(4)
    # nível 1 (índice 0) = 4 ; nível 4 (índice 3) = 10
    assert resultado[0] == 4
    assert resultado[3] == 10


def test_r1_ultimo_elemento_corresponde_ao_nivel_n():
    n = 5
    resultado = make_a_pile(n)
    # Nível n (índice n-1) = n + 2*(n-1)
    assert resultado[n - 1] == n + 2 * (n - 1)


# R1 — Diferença constante de 2 entre níveis consecutivos (próximo ímpar/par).

def test_r1_diferenca_entre_niveis_consecutivos_e_dois():
    resultado = make_a_pile(10)
    for anterior, atual in zip(resultado, resultado[1:]):
        assert atual - anterior == 2
