import pytest
from alvo import f


# R1: para cada índice i (começando em 1), se i é par o elemento é i!,
# se i é ímpar o elemento é a soma de 1 até i.

def test_r1_exemplo_da_docstring_n5():
    # f(5) == [1, 2, 6, 24, 15]
    assert f(5) == [1, 2, 6, 24, 15]


def test_r1_lista_tem_tamanho_n():
    assert len(f(5)) == 5
    assert len(f(1)) == 1
    assert len(f(10)) == 10


def test_r1_primeiro_elemento_indice_1_e_soma_1_ate_1():
    # i = 1 é ímpar: soma de 1 até 1 = 1
    assert f(1) == [1]


def test_r1_segundo_elemento_indice_2_e_fatorial_de_2():
    # i = 2 é par: 2! = 2
    assert f(2) == [1, 2]


def test_r1_indice_impar_usa_soma_1_ate_i():
    # i = 3 é ímpar: 1+2+3 = 6
    # i = 5 é ímpar: 1+2+3+4+5 = 15
    resultado = f(5)
    assert resultado[2] == 6
    assert resultado[4] == 15


def test_r1_indice_par_usa_fatorial():
    # i = 2 -> 2! = 2 ; i = 4 -> 4! = 24
    resultado = f(4)
    assert resultado[1] == 2
    assert resultado[3] == 24


def test_r1_fatorial_de_6_no_indice_6():
    # i = 6 é par: 6! = 720 ; soma 1..5 não se aplica
    resultado = f(6)
    assert resultado[5] == 720


def test_r1_soma_de_1_ate_7_no_indice_7():
    # i = 7 é ímpar: 1+...+7 = 28
    resultado = f(7)
    assert resultado[6] == 28


def test_r1_sequencia_completa_n10():
    # i:        1  2  3   4    5   6     7   8      9    10
    # esperado: 1  2  6  24   15  720    28  40320  45  3628800
    esperado = [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800]
    assert f(10) == esperado


def test_r1_valor_limite_n_zero_retorna_lista_vazia():
    # Fronteira: lista de tamanho 0
    assert f(0) == []


def test_r1_valor_limite_n_um():
    # Fronteira inferior de índices (i começa em 1)
    assert f(1) == [1]
