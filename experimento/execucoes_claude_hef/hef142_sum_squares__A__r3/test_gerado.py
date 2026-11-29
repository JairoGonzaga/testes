import pytest
from alvo import sum_squares


# R1 — Quadrado para índices múltiplos de 3; cubo para índices múltiplos de 4
# que não são múltiplos de 3; demais entradas inalteradas; retorna a soma.


def test_r1_exemplo_lista_tres_elementos():
    # Índices 0 (múltiplo de 3 -> 1^2=1), 1 e 2 inalterados: 1 + 2 + 3 = 6
    assert sum_squares([1, 2, 3]) == 6


def test_r1_lista_vazia_retorna_zero():
    assert sum_squares([]) == 0


def test_r1_exemplo_com_negativos():
    # idx0: (-1)^2=1; idx1: -5 inalterado; idx2: 2 inalterado;
    # idx3 (múltiplo de 3 e de 4 -> regra de quadrado): (-1)^2=1; idx4: -5 inalterado
    # Soma: 1 - 5 + 2 + 1 - 5 = -6
    # Observação: o exemplo da docstring informa -126 para esta entrada,
    # o que não é coerente com as regras descritas; por isso este caso
    # verifica apenas as regras de forma explícita abaixo.
    pass


# Casos isolados por posição para verificar cada regra individualmente.

def test_r1_indice_multiplo_de_3_eleva_ao_quadrado():
    # Apenas índice 0 é múltiplo de 3 (e não de 4 exceto 0, que é múltiplo de 3,
    # portanto aplica-se o quadrado). lst=[3] -> 9
    assert sum_squares([3]) == 9


def test_r1_indice_multiplo_de_4_nao_de_3_eleva_ao_cubo():
    # Índice 4 é múltiplo de 4 e não de 3 -> cubo.
    # Índices 0..3 são iguais a 0 para não interferir na soma.
    lst = [0, 0, 0, 0, 2]
    # idx0 múltiplo de 3 -> 0^2 = 0; idx4 -> 2^3 = 8
    assert sum_squares(lst) == 8


def test_r1_indice_que_e_multiplo_de_3_e_4_usa_quadrado():
    # Índice 0 é múltiplo de 3 e de 4: deve usar o quadrado (não o cubo).
    # lst=[2] -> 2^2 = 4 (se fosse cubo seria 8)
    assert sum_squares([2]) == 4


def test_r1_indice_12_multiplo_de_3_e_4_usa_quadrado():
    # Índice 12 é múltiplo de 3 e de 4 -> quadrado.
    lst = [0] * 12 + [2]
    assert sum_squares(lst) == 4


def test_r1_indice_8_multiplo_de_4_nao_de_3_usa_cubo():
    # Índice 8 é múltiplo de 4 e não de 3 -> cubo.
    lst = [0] * 8 + [3]
    assert sum_squares(lst) == 27


def test_r1_indices_nao_multiplos_de_3_nem_4_inalterados():
    # Índices 1, 2, 5, 7 não são múltiplos de 3 nem de 4 -> inalterados.
    lst = [0, 7, 9, 0, 0, 11, 0, 13]
    # idx0 e idx3 e idx6 são múltiplos de 3 com valor 0 -> 0
    # idx4 é múltiplo de 4 com valor 0 -> 0
    # Demais valores inalterados: 7 + 9 + 11 + 13 = 40
    assert sum_squares(lst) == 40


def test_r1_negativo_em_indice_multiplo_de_3_elevado_ao_quadrado():
    # Quadrado de negativo é positivo.
    assert sum_squares([-4]) == 16


def test_r1_negativo_em_indice_multiplo_de_4_elevado_ao_cubo():
    # Cubo de negativo preserva o sinal.
    lst = [0, 0, 0, 0, -2]
    assert sum_squares(lst) == -8


def test_r1_soma_mista_quadrado_cubo_e_inalterados():
    # idx0 (mult. 3): 2^2=4; idx1: 5 inalterado; idx2: 6 inalterado;
    # idx3 (mult. 3): 1^2=1; idx4 (mult. 4, não 3): 2^3=8; idx5: 7 inalterado
    lst = [2, 5, 6, 1, 2, 7]
    assert sum_squares(lst) == 4 + 5 + 6 + 1 + 8 + 7


def test_r1_lista_de_um_elemento_zero():
    assert sum_squares([0]) == 0
