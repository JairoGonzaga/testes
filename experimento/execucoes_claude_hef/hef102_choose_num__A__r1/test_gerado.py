import pytest
from alvo import choose_num


# R1: retorna o maior inteiro par no intervalo [x, y]; se não existir, retorna -1.

def test_r1_exemplo_docstring_intervalo_com_par():
    # Exemplo explícito da docstring: 14 é o maior par em [12, 15]
    assert choose_num(12, 15) == 14


def test_r1_exemplo_docstring_intervalo_invertido_retorna_menos_um():
    # Exemplo explícito da docstring: x > y, não há intervalo válido
    assert choose_num(13, 12) == -1


def test_r1_intervalo_com_um_unico_par_nos_limites_inferiores():
    # [4, 5] contém apenas o par 4
    assert choose_num(4, 5) == 4


def test_r1_intervalo_com_um_unico_par_no_limite_superior():
    # [5, 6] contém apenas o par 6, que está no limite superior (inclusivo)
    assert choose_num(5, 6) == 6


def test_r1_retorna_maior_par_quando_limite_superior_e_par():
    # [2, 10] contém vários pares; o maior é o próprio limite superior 10
    assert choose_num(2, 10) == 10


def test_r1_retorna_maior_par_quando_limite_superior_e_impar():
    # [2, 9] contém pares 2, 4, 6, 8; o maior é 8
    assert choose_num(2, 9) == 8


def test_r1_limite_inferior_e_superior_iguais_par():
    # Intervalo degenerado [8, 8]: o único inteiro é par
    assert choose_num(8, 8) == 8


def test_r1_limite_inferior_e_superior_iguais_impar():
    # Intervalo degenerado [7, 7]: o único inteiro não é par
    assert choose_num(7, 7) == -1


def test_r1_intervalo_somente_impares_retorna_menos_um():
    # [3, 5] contém apenas 3, 4, 5 -> 4 é par, então este caso não é só ímpares.
    # Usa [5, 7]: só 5, 6, 7 -> 6 é par. Para só ímpares, usa [7, 7] já coberto;
    # aqui testa [9, 9] como outro intervalo unitário ímpar.
    assert choose_num(9, 9) == -1


def test_r1_intervalo_longo_com_muitos_pares_retorna_maior():
    # [1, 100]: o maior par é 100
    assert choose_num(1, 100) == 100


def test_r1_intervalo_longo_com_limite_superior_impar():
    # [1, 99]: o maior par é 98
    assert choose_num(1, 99) == 98


def test_r1_x_maior_que_y_retorna_menos_um_mesmo_com_pares_entre_eles():
    # x > y: intervalo vazio mesmo que existam pares entre os valores
    assert choose_num(20, 10) == -1


@pytest.mark.parametrize("x, y, esperado", [
    (1, 2, 2),    # intervalo pequeno, par no limite superior
    (1, 3, 2),    # par interno, ímpar no limite superior
    (10, 11, 10), # par no limite inferior
    (11, 12, 12), # par no limite superior
    (11, 11, -1), # único inteiro ímpar
    (12, 12, 12), # único inteiro par
    (13, 12, -1), # x > y
])
def test_r1_parametrizado_casos_de_fronteira(x, y, esperado):
    assert choose_num(x, y) == esperado
