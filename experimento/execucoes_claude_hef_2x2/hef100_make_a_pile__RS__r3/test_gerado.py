import pytest
from alvo import make_a_pile


# R1 — Primeiro nível tem n pedras; sequência de n níveis com passo 2.

def test_r1_exemplo_docstring_n3():
    # Exemplo da docstring: make_a_pile(3) -> [3, 5, 7]
    assert make_a_pile(3) == [3, 5, 7]


def test_r1_n1_um_unico_nivel():
    # Limite inferior de n positivo: um único nível com n pedras
    assert make_a_pile(1) == [1]


def test_r1_n2_par_dois_niveis():
    # n par: próximo nível é par (passo 2)
    assert make_a_pile(2) == [2, 4]


def test_r1_n4_par_quatro_niveis():
    assert make_a_pile(4) == [4, 6, 8, 10]


def test_r1_n5_impar_cinco_niveis():
    # n ímpar: próximo nível é ímpar (passo 2)
    assert make_a_pile(5) == [5, 7, 9, 11, 13]


def test_r1_n7_impar_sete_niveis():
    assert make_a_pile(7) == [7, 9, 11, 13, 15, 17, 19]


def test_r1_primeiro_nivel_sempre_igual_a_n():
    # O primeiro elemento é sempre n
    for n in range(1, 20):
        assert make_a_pile(n)[0] == n


def test_r1_tamanho_da_lista_igual_a_n():
    # Retorna exatamente n níveis
    for n in range(1, 20):
        assert len(make_a_pile(n)) == n


def test_r1_passo_entre_niveis_e_dois():
    # Diferença constante de 2 entre níveis consecutivos
    for n in range(1, 20):
        pilha = make_a_pile(n)
        for i in range(1, len(pilha)):
            assert pilha[i] - pilha[i - 1] == 2


def test_r1_paridade_preservada_entre_niveis():
    # Níveis mantêm a paridade de n
    for n in range(1, 20):
        pilha = make_a_pile(n)
        assert all(x % 2 == n % 2 for x in pilha)


def test_r1_ultimo_nivel_formula_n_mais_2_n_menos_1():
    # Último elemento: n + 2*(n-1)
    for n in range(1, 20):
        assert make_a_pile(n)[-1] == n + 2 * (n - 1)


def test_r1_retorno_e_lista():
    assert isinstance(make_a_pile(3), list)


def test_r1_n_zero_retorna_lista_vazia():
    # Caminho do laço com range(0): nenhum nível gerado.
    # Entrada fora da especificação (n positivo), fixa o comportamento atual.
    assert make_a_pile(0) == []


def test_r1_n_negativo_retorna_lista_vazia():
    # range(-k) é vazio: comportamento atual para entrada inválida.
    assert make_a_pile(-3) == []


def test_r1_n_grande_limite_comportamento():
    # Valor maior para fixar a fórmula em escala
    n = 100
    pilha = make_a_pile(n)
    assert len(pilha) == 100
    assert pilha[0] == 100
    assert pilha[-1] == 100 + 2 * 99
    assert pilha[1] == 102
