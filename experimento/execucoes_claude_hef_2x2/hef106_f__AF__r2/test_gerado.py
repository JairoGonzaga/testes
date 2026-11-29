import pytest
from alvo import f


# R1 — Lista de tamanho n; índice i (1-based): fatorial de i se i par,
# soma de 1 a i se i ímpar. Exemplo: f(5) == [1, 2, 6, 24, 15]


def test_r1_exemplo_da_docstring():
    # Verifica o exemplo fornecido na especificação
    assert f(5) == [1, 2, 6, 24, 15]


def test_r1_tamanho_da_lista_igual_a_n():
    # Verifica que o tamanho do resultado é n
    assert len(f(5)) == 5
    assert len(f(10)) == 10


def test_r1_n_igual_a_1():
    # Valor-limite: único elemento, i=1 (ímpar) -> soma de 1 a 1 = 1
    assert f(1) == [1]


def test_r1_n_igual_a_2():
    # Valor-limite: i=1 -> 1 (soma), i=2 (par) -> 2! = 2
    assert f(2) == [1, 2]


def test_r1_n_igual_a_3():
    # i=3 (ímpar) -> 1+2+3 = 6
    assert f(3) == [1, 2, 6]


def test_r1_indices_pares_sao_fatoriais():
    # Para i par, o elemento deve ser i!
    resultado = f(8)
    assert resultado[1] == 2       # i=2 -> 2!
    assert resultado[3] == 24      # i=4 -> 4!
    assert resultado[5] == 720     # i=6 -> 6!
    assert resultado[7] == 40320   # i=8 -> 8!


def test_r1_indices_impares_sao_somas():
    # Para i ímpar, o elemento deve ser 1+2+...+i
    resultado = f(9)
    assert resultado[0] == 1       # i=1 -> 1
    assert resultado[2] == 6       # i=3 -> 1+2+3
    assert resultado[4] == 15      # i=5 -> 1+2+3+4+5
    assert resultado[6] == 28      # i=7 -> 1+...+7
    assert resultado[8] == 45      # i=9 -> 1+...+9


def test_r1_fatorial_de_i_par_com_i_maior():
    # Verifica fatoriais de pares maiores para garantir a regra
    resultado = f(10)
    assert resultado[9] == 3628800  # i=10 -> 10!


def test_r1_soma_de_i_impar_com_i_maior():
    # Verifica soma para ímpar maior
    resultado = f(11)
    assert resultado[10] == 66      # i=11 -> 1+...+11
