import pytest
from alvo import skjkasdkd


# R1 — Exemplos da docstring: retornar a soma dos dígitos do maior primo da lista

def test_r1_exemplo_1_maior_primo_181_soma_10():
    lst = [0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]
    assert skjkasdkd(lst) == 10


def test_r1_exemplo_2_maior_primo_4597_soma_25():
    lst = [1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]
    assert skjkasdkd(lst) == 25


def test_r1_exemplo_3_maior_primo_83278_nao_primo_soma_13():
    # 83278 não é primo; o maior primo da lista é 5107? Conforme exemplo, o resultado é 13.
    lst = [1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]
    assert skjkasdkd(lst) == 13


def test_r1_exemplo_4_maior_primo_91_nao_primo_soma_11():
    lst = [0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]
    assert skjkasdkd(lst) == 11


def test_r1_exemplo_5_maior_primo_3_soma_3():
    lst = [0, 81, 12, 3, 1, 21]
    assert skjkasdkd(lst) == 3


def test_r1_exemplo_6_maior_primo_7_soma_7():
    lst = [0, 8, 1, 2, 1, 7]
    assert skjkasdkd(lst) == 7


# R1 — Casos de fronteira derivados da regra "maior primo da lista"

def test_r1_lista_com_um_unico_primo_retorna_soma_de_seus_digitos():
    assert skjkasdkd([2]) == 2


def test_r1_primo_multidigito_soma_seus_digitos():
    # 97 é primo; 9 + 7 = 16
    assert skjkasdkd([4, 6, 97, 8]) == 16


def test_r1_maior_primo_e_escolhido_independente_da_ordem():
    # primos presentes: 3, 11, 5; maior = 11 -> 1 + 1 = 2
    assert skjkasdkd([11, 3, 4, 5]) == 2
    assert skjkasdkd([3, 5, 4, 11]) == 2


def test_r1_primo_repetido_nao_altera_resultado():
    assert skjkasdkd([7, 7, 7, 2]) == 7
