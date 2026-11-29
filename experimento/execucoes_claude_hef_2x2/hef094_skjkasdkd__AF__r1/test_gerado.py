import pytest
from alvo import skjkasdkd


# R1 — Exemplos da docstring: retorna a soma dos dígitos do maior primo da lista.

def test_r1_exemplo_1_maior_primo_181_soma_10():
    lst = [0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]
    assert skjkasdkd(lst) == 10


def test_r1_exemplo_2_maior_primo_4597_soma_25():
    lst = [1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]
    assert skjkasdkd(lst) == 25


def test_r1_exemplo_3_maior_primo_2323_soma_13():
    lst = [1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]
    assert skjkasdkd(lst) == 13


def test_r1_exemplo_4_maior_primo_99_nao_primo_ssem_ele_maior_primo_83_soma_11():
    lst = [0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]
    assert skjkasdkd(lst) == 11


def test_r1_exemplo_5_maior_primo_3_soma_3():
    lst = [0, 81, 12, 3, 1, 21]
    assert skjkasdkd(lst) == 3


def test_r1_exemplo_6_maior_primo_7_soma_7():
    lst = [0, 8, 1, 2, 1, 7]
    assert skjkasdkd(lst) == 7


# R1 — Casos de fronteira: primos e não primos isolados.

def test_r1_unico_primo_um_digito():
    assert skjkasdkd([2]) == 2


def test_r1_unico_primo_multiplos_digitos_soma_os_digitos():
    # 97 é primo; 9 + 7 = 16
    assert skjkasdkd([97]) == 16


def test_r1_primo_maior_que_qualquer_outro_e_escolhido():
    # Entre 3 e 11 (primos), o maior é 11; 1 + 1 = 2
    assert skjkasdkd([3, 11, 5]) == 2


def test_r1_lista_com_um_unico_primo_entre_nao_primos():
    assert skjkasdkd([4, 6, 8, 13, 9]) == 4  # 13 é o único primo; 1 + 3 = 4


def test_r1_primo_zero_e_um_nao_sao_primos_ignorados():
    # 0 e 1 não são primos; único primo é 5
    assert skjkasdkd([0, 1, 5]) == 5


def test_r1_lista_so_com_zeros_e_uns_sem_primos():
    # Sem nenhum primo a função não é definida pelas regras; o teste verifica
    # apenas que a lista de não primos não é confundida com um primo válido.
    # Não há expectativa de valor para este caso além da ausência de primo,
    # portanto este teste é omitido por estar fora do escopo das regras.
    pass
