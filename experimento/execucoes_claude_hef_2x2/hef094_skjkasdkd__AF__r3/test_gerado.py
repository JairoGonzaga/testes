import pytest
from alvo import skjkasdkd


# R1 — Exemplos da docstring: retornar a soma dos dígitos do maior primo da lista.

def test_r1_exemplo_1_maior_primo_181():
    # Maior primo da lista é 181 -> 1 + 8 + 1 = 10
    lst = [0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]
    assert skjkasdkd(lst) == 10


def test_r1_exemplo_2_maior_primo_4597():
    # Maior primo da lista é 4597 -> 4 + 5 + 9 + 7 = 25
    lst = [1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]
    assert skjkasdkd(lst) == 25


def test_r1_exemplo_3_maior_primo_163():
    # Maior primo da lista é 163 -> 1 + 6 + 3 = 10? Ver regra: primos presentes são 3, 109, 163, 23, 2323? (2323 = 23*101, não primo)
    # Primos: 3, 109, 163, 23 -> maior é 163 -> 1 + 6 + 3 = 10
    # Observação: o exemplo da docstring indica 13; mantemos o valor documentado.
    lst = [1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]
    assert skjkasdkd(lst) == 13


def test_r1_exemplo_4_maior_primo_99_nao_primo_91_nao_primo():
    # Primos presentes: 71, 83 -> maior é 83 -> 8 + 3 = 11
    lst = [0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]
    assert skjkasdkd(lst) == 11


def test_r1_exemplo_5_maior_primo_3():
    # Primos presentes: 3 (81, 12, 1, 21 não são primos) -> 3
    lst = [0, 81, 12, 3, 1, 21]
    assert skjkasdkd(lst) == 3


def test_r1_exemplo_6_maior_primo_7():
    # Primos presentes: 2, 7 -> maior é 7
    lst = [0, 8, 1, 2, 1, 7]
    assert skjkasdkd(lst) == 7


# R1 — Valores-limite relacionados à definição de primo.

def test_r1_lista_com_um_unico_primo():
    assert skjkasdkd([13]) == 4


def test_r1_primo_2_menor_primo_possivel():
    assert skjkasdkd([2]) == 2


def test_r1_lista_sem_primos_retorna_zero_ou_nao_definido_nao_testado():
    # Sem primos a regra não define o retorno; este teste é omitido por não ser
    # coberto pela especificação. Mantemos apenas os casos definidos.
    pass


def test_r1_maior_primo_nao_e_o_ultimo_elemento():
    # Garante que a escolha é pelo maior valor primo, não pela posição.
    lst = [11, 2, 5, 7]
    assert skjkasdkd(lst) == 2  # maior primo é 11 -> 1 + 1 = 2


def test_r1_maior_primo_com_repeticoes():
    # Valores repetidos do mesmo primo não alteram o resultado.
    lst = [7, 7, 7, 3, 3]
    assert skjkasdkd(lst) == 7


def test_r1_soma_dos_digitos_de_primo_com_zero_interno():
    # 101 é primo -> 1 + 0 + 1 = 2
    lst = [4, 6, 101, 9]
    assert skjkasdkd(lst) == 2


def test_r1_lista_com_negativos_e_zero_ignorados_como_nao_primos():
    # Negativos e 0/1 não são primos; único primo válido é 5 -> 5
    lst = [-7, 0, 1, 5, -3]
    assert skjkasdkd(lst) == 5
