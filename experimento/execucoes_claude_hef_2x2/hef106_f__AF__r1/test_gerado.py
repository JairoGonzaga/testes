import pytest
from alvo import f


# R1 — Lista de tamanho n; índice i (começando em 1) recebe fatorial(i) se i par,
# ou soma de 1..i se i ímpar.

def test_r1_exemplo_da_especificacao():
    # Caso dado na docstring: f(5) == [1, 2, 6, 24, 15]
    assert f(5) == [1, 2, 6, 24, 15]


def test_r1_tamanho_da_lista_igual_a_n():
    assert len(f(5)) == 5
    assert len(f(10)) == 10


def test_r1_primeiro_elemento_i1_impar_soma_1_ate_1():
    # i = 1 é ímpar: soma de 1 até 1 = 1
    assert f(1) == [1]


def test_r1_segundo_elemento_i2_par_fatorial():
    # i = 2 é par: 2! = 2
    assert f(2) == [1, 2]


def test_r1_terceiro_elemento_i3_impar_soma():
    # i = 3 é ímpar: 1 + 2 + 3 = 6
    assert f(3)[2] == 6


def test_r1_quarto_elemento_i4_par_fatorial():
    # i = 4 é par: 4! = 24
    assert f(4)[3] == 24


def test_r1_quinto_elemento_i5_impar_soma():
    # i = 5 é ímpar: 1 + 2 + 3 + 4 + 5 = 15
    assert f(5)[4] == 15


def test_r1_indice_par_usa_fatorial_em_lista_maior():
    resultado = f(6)
    # i = 6 (par): 6! = 720
    assert resultado[5] == 720


def test_r1_indice_impar_usa_soma_em_lista_maior():
    resultado = f(7)
    # i = 7 (ímpar): 1+...+7 = 28
    assert resultado[6] == 28


def test_r1_lista_completa_para_n_6():
    # i:1 soma=1, i:2 fat=2, i:3 soma=6, i:4 fat=24, i:5 soma=15, i:6 fat=720
    assert f(6) == [1, 2, 6, 24, 15, 720]


def test_r1_valor_limite_n_zero_retorna_lista_vazia():
    # Fronteira: tamanho 0 deve produzir lista vazia
    assert f(0) == []
