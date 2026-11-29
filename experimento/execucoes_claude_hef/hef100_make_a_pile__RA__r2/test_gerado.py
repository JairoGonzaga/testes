import pytest
from alvo import make_a_pile


# R1 — Primeiro nível tem n pedras; os níveis seguintes seguem a sequência
# de passo 2 (ímpares se n é ímpar, pares se n é par).

def test_r1_exemplo_docstring_n3():
    # Exemplo literal da docstring
    assert make_a_pile(3) == [3, 5, 7]


def test_r1_primeiro_nivel_igual_a_n():
    # O primeiro elemento é sempre n
    assert make_a_pile(3)[0] == 3
    assert make_a_pile(4)[0] == 4
    assert make_a_pile(10)[0] == 10


def test_r1_n1_um_unico_nivel():
    # Menor entrada positiva: apenas um nível
    assert make_a_pile(1) == [1]


def test_r1_n2_dois_niveis_pares():
    assert make_a_pile(2) == [2, 4]


def test_r1_n4_quatro_niveis_pares():
    assert make_a_pile(4) == [4, 6, 8, 10]


def test_r1_n5_cinco_niveis_impares():
    assert make_a_pile(5) == [5, 7, 9, 11, 13]


def test_r1_n6_seis_niveis_pares():
    assert make_a_pile(6) == [6, 8, 10, 12, 14, 16]


def test_r1_n7_sete_niveis_impares():
    assert make_a_pile(7) == [7, 9, 11, 13, 15, 17, 19]


def test_r1_tamanho_da_lista_igual_a_n():
    # Uma lista com n níveis
    for n in range(1, 20):
        assert len(make_a_pile(n)) == n


def test_r1_retorno_e_lista():
    assert isinstance(make_a_pile(3), list)
    assert isinstance(make_a_pile(1), list)


def test_r1_elementos_sao_inteiros():
    assert all(isinstance(x, int) for x in make_a_pile(8))


# R1 — Regra de incremento: cada nível soma 2 ao anterior

def test_r1_incremento_constante_de_dois_entre_niveis():
    for n in range(1, 15):
        pile = make_a_pile(n)
        diffs = [pile[i + 1] - pile[i] for i in range(len(pile) - 1)]
        assert all(d == 2 for d in diffs)


def test_r1_paridade_preservada_entre_niveis():
    # Se n é ímpar, todos os níveis são ímpares; se par, todos pares
    assert all(x % 2 == 1 for x in make_a_pile(5))
    assert all(x % 2 == 0 for x in make_a_pile(6))


def test_r1_formula_do_i_esimo_nivel():
    # Elemento de índice i equivale a n + 2*i
    n = 9
    pile = make_a_pile(n)
    for i in range(n):
        assert pile[i] == n + 2 * i


# R1 — Valor-limite entre ímpar e par (fronteira de paridade de n)

def test_r1_fronteira_paridade_n_par_vs_impar():
    assert make_a_pile(2) == [2, 4]   # par
    assert make_a_pile(3) == [3, 5, 7]  # ímpar


def test_r1_ultimo_nivel_formula():
    # Último nível = n + 2*(n-1)
    for n in [1, 2, 3, 10]:
        assert make_a_pile(n)[-1] == n + 2 * (n - 1)


# R1 — Entradas de tamanho grande

def test_r1_entrada_grande_tamanho_e_valores():
    n = 100
    pile = make_a_pile(n)
    assert len(pile) == 100
    assert pile[0] == 100
    assert pile[-1] == 100 + 2 * 99


# R1 — Entradas inválidas (zero e negativos): o código atual não as trata.
# O comportamento observado é o que se fixa: range de n <= 0 é vazio.

def test_r1_entrada_zero_retorna_lista_vazia():
    assert make_a_pile(0) == []


def test_r1_entrada_negativa_retorna_lista_vazia():
    assert make_a_pile(-1) == []
    assert make_a_pile(-5) == []


# Caminho de laço: range(n) executa zero vezes quando n <= 0 e n vezes quando n > 0

def test_r1_laco_executa_zero_vezes_para_n_zero():
    assert make_a_pile(0) == []


def test_r1_laco_executa_uma_vez_para_n_um():
    assert make_a_pile(1) == [1]
