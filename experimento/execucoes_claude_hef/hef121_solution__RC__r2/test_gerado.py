import pytest
from alvo import solution


# ---------------------------------------------------------------------------
# R1 - Soma dos elementos ímpares que estão em posições pares (índice 0, 2, 4...)
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_1():
    assert solution([5, 8, 7, 1]) == 12


def test_r1_exemplo_docstring_2():
    assert solution([3, 3, 3, 3, 3]) == 9


def test_r1_exemplo_docstring_3():
    assert solution([30, 13, 24, 321]) == 0


# Caminho: lista com um único elemento (índice 0 é par)
def test_r1_lista_unitaria_impar_na_posicao_par():
    assert solution([7]) == 7


def test_r1_lista_unitaria_par_na_posicao_par():
    assert solution([4]) == 0


def test_r1_lista_unitaria_zero():
    assert solution([0]) == 0


# Caminho: ímpar em posição ímpar não é somado
def test_r1_impar_em_posicao_impar_nao_somado():
    assert solution([2, 9]) == 0


def test_r1_ímpar_so_em_posicoes_impares():
    assert solution([2, 5, 4, 7, 6, 9]) == 0


# Caminho: par em posição par não é somado
def test_r1_par_em_posicao_par_nao_somado():
    assert solution([2, 3, 4, 5]) == 0


# Caminho: ímpar em posição par é somado
def test_r1_impares_todos_posicoes_pares_somados():
    assert solution([1, 2, 3, 4, 5]) == 9


# Valores-limite de paridade: 0 (par) e 1 (ímpar)
def test_r1_limite_zero_e_um():
    assert solution([0, 1, 0, 1]) == 0


def test_r1_limite_um_em_posicao_par():
    assert solution([1, 0]) == 1


# Valores negativos: x % 2 == 1 em Python para ímpares negativos?
# -3 % 2 == 1 em Python (resultado sempre não-negativo para módulo 2)
def test_r1_negativo_impar_em_posicao_par_somado():
    assert solution([-3, 10, -5]) == -8


def test_r1_negativo_par_em_posicao_par_nao_somado():
    assert solution([-4, 3]) == 0


def test_r1_negativo_impar_em_posicao_impar_nao_somado():
    assert solution([2, -7]) == 0


# Valores grandes
def test_r1_valores_grandes():
    assert solution([10**9 + 1, 0, 10**9 + 3]) == 2 * 10**9 + 4


# Lista vazia (fora do domínio, mas o código atual retorna 0)
def test_r1_lista_vazia_retorna_zero():
    assert solution([]) == 0


# Elementos repetidos e soma acumulada
def test_r1_soma_acumulada_repetidos():
    assert solution([5, 5, 5, 5, 5, 5]) == 15


# Mistura de sinais e paridades
def test_r1_mistura_sinais_e_paridades():
    assert solution([-1, 2, 3, -4, 5, 6, -7]) == -1 + 3 + 5 - 7


# Tipo de retorno: inteiro
def test_r1_retorno_e_inteiro():
    assert isinstance(solution([1, 2, 3]), int)
