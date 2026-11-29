import pytest
from alvo import can_arrange


# R1 — retorna o maior índice i tal que arr[i] < arr[i-1]; senão -1.

# --- Exemplos da docstring ---

def test_r1_exemplo_docstring_retorna_indice_3():
    # arr[3]=3 < arr[2]=4 -> índice 3 é o último que quebra a ordem
    assert can_arrange([1, 2, 4, 3, 5]) == 3


def test_r1_exemplo_docstring_sem_quebra_retorna_menos_1():
    assert can_arrange([1, 2, 3]) == -1


# --- Caminho: lista ordenada crescente (condição nunca verdadeira) ---

def test_r1_lista_crescente_longa_retorna_menos_1():
    assert can_arrange([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == -1


# --- Caminho: laço não executa (len(arr) <= 1) ---

def test_r1_lista_vazia_retorna_menos_1():
    assert can_arrange([]) == -1


def test_r1_lista_um_elemento_retorna_menos_1():
    assert can_arrange([42]) == -1


def test_r1_lista_um_elemento_negativo_retorna_menos_1():
    assert can_arrange([-7]) == -1


# --- Caminho: laço executa com len == 2 (limite inferior do laço) ---

def test_r1_dois_elementos_crescentes_retorna_menos_1():
    assert can_arrange([1, 2]) == -1


def test_r1_dois_elementos_decrescentes_retorna_1():
    # i=1: arr[1]=1 < arr[0]=2 -> ind=1
    assert can_arrange([2, 1]) == 1


# --- Fronteira da comparação arr[i] < arr[i-1] ---

def test_r1_fronteira_quebra_no_primeiro_par_retorna_1():
    assert can_arrange([5, 4, 6, 7]) == 1


def test_r1_fronteira_quebra_no_ultimo_par_retorna_ultimo_indice():
    assert can_arrange([1, 2, 3, 5, 4]) == 4


def test_r1_quebra_so_no_meio_retorna_esse_indice():
    assert can_arrange([1, 3, 2, 4, 5]) == 2


# --- Múltiplas quebras: deve retornar o MAIOR índice (última atualização de ind) ---

def test_r1_multiplas_quebras_retorna_maior_indice():
    # quebras em i=1 (2<3) e i=3 (1<4)
    assert can_arrange([3, 2, 4, 1, 5]) == 3


def test_r1_todas_posicoes_decrescentes_retorna_ultimo_indice():
    assert can_arrange([5, 4, 3, 2, 1]) == 4


def test_r1_quebras_consecutivas_retorna_ultimo_indice():
    assert can_arrange([1, 3, 2, 1]) == 3


# --- Valores negativos e de sinal misto ---

def test_r1_negativos_crescentes_retorna_menos_1():
    assert can_arrange([-5, -3, -1, 0, 2]) == -1


def test_r1_negativos_com_quebra_retorna_indice():
    # arr[2]=-4 < arr[1]=-2 -> índice 2
    assert can_arrange([-5, -2, -4, 0]) == 2


def test_r1_zero_como_fronteira_retorna_indice():
    # arr[2]=-1 < arr[1]=0 -> índice 2
    assert can_arrange([-3, 0, -1, 4]) == 2


# --- Valores grandes e pequenos (limites numéricos) ---

def test_r1_inteiros_grandes_com_quebra():
    big = 10**18
    assert can_arrange([big, big + 1, big - 1]) == 2


def test_r1_floats_com_quebra_retorna_indice():
    assert can_arrange([1.0, 2.5, 2.0, 3.0]) == 2


def test_r1_floats_crescentes_retorna_menos_1():
    assert can_arrange([0.1, 0.2, 0.3]) == -1


# --- Entradas inválidas (comportamento atual: propagação de exceção) ---

def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        can_arrange(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        can_arrange(5)


def test_r1_lista_com_none_levanta_type_error():
    # comparação None < int não é suportada
    with pytest.raises(TypeError):
        can_arrange([1, None, 3])


def test_r1_lista_mista_str_int_levanta_type_error():
    with pytest.raises(TypeError):
        can_arrange([1, "2", 3])


# --- Tuplas e outros iteráveis indexáveis ---

def test_r1_tupla_com_quebra_retorna_indice():
    assert can_arrange((1, 2, 4, 3, 5)) == 3


def test_r1_tupla_vazia_retorna_menos_1():
    assert can_arrange(()) == -1


def test_r1_string_comparavel_retorna_indice():
    # caracteres comparáveis pela ordem lexicográfica
    assert can_arrange("abdc") == 3
