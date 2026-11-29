import pytest

from alvo import max_element


# R1 — Retorna o maior elemento da lista (exemplos da docstring)

def test_r1_docstring_exemplo_inteiros_positivos():
    assert max_element([1, 2, 3]) == 3


def test_r1_docstring_exemplo_com_negativos_e_repeticoes():
    assert max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == 123


# Caminhos do código: inicialização m = l[0]; laço; condição "e > m" (verdadeira/falsa); retorno m

def test_r1_lista_com_um_elemento_retorna_o_proprio_elemento():
    # Laço executa uma vez; condição e > m é falsa para o próprio elemento
    assert max_element([7]) == 7


def test_r1_maximo_no_primeiro_elemento():
    # Condição e > m nunca é verdadeira após a inicialização
    assert max_element([10, 1, 2, 3]) == 10


def test_r1_maximo_no_ultimo_elemento():
    # Condição e > m torna-se verdadeira apenas na última iteração
    assert max_element([1, 2, 3, 10]) == 10


def test_r1_maximo_no_meio_da_lista():
    assert max_element([1, 9, 4, 2]) == 9


def test_r1_lista_crescente():
    assert max_element([1, 2, 3, 4, 5]) == 5


def test_r1_lista_decrescente():
    assert max_element([5, 4, 3, 2, 1]) == 5


def test_r1_todos_elementos_iguais():
    # Condição e > m é sempre falsa; retorna o valor inicial
    assert max_element([4, 4, 4, 4]) == 4


def test_r1_elementos_repetidos_no_maximo():
    assert max_element([3, 8, 8, 2, 8]) == 8


# Valores-limite da comparação e > m

def test_r1_limite_diferenca_minima_positiva():
    # e > m com diferença de 1 (lado verdadeiro no limite)
    assert max_element([5, 6]) == 6


def test_r1_limite_sem_diferenca_retorna_mesmo_valor():
    # e == m não satisfaz e > m (lado falso no limite)
    assert max_element([6, 6]) == 6


def test_r1_limite_segundo_elemento_menor_nao_substitui():
    assert max_element([6, 5]) == 6


def test_r1_limite_zero_como_maximo():
    assert max_element([-3, -1, 0, -2]) == 0


def test_r1_limite_todos_negativos():
    assert max_element([-5, -3, -10, -4]) == -3


def test_r1_limite_inteiro_zero_isolado():
    assert max_element([0]) == 0


def test_r1_limite_negativo_isolado():
    assert max_element([-42]) == -42


# Entradas com tipos numéricos mistos (comparação > funciona entre int e float)

def test_r1_mistura_int_e_float_retorna_maior_float():
    assert max_element([1, 2.5, 2]) == 2.5


def test_r1_floats_negativos_e_positivos():
    assert max_element([-0.5, -1.25, 0.75, 0.5]) == 0.75


def test_r1_valores_grandes():
    assert max_element([10**12, 10**6, 10**15, 3]) == 10**15


# Entradas inválidas: o código acessa l[0] sem validação

def test_r1_lista_vazia_levanta_indexerror():
    # Comportamento atual: l[0] em lista vazia lança IndexError
    with pytest.raises(IndexError):
        max_element([])


def test_r1_lista_com_tipos_incomparaveis_levanta_typeerror():
    # Comparação entre str e int lança TypeError
    with pytest.raises(TypeError):
        max_element([1, "a", 3])


def test_r1_none_como_entrada_levanta_typeerror():
    # None não é iterável; o acesso l[0] lança TypeError
    with pytest.raises(TypeError):
        max_element(None)
