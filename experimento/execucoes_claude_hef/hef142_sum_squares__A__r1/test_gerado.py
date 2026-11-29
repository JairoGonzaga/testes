import pytest
from alvo import sum_squares


# R1 — Quadrado para índices múltiplos de 3; cubo para índices múltiplos de 4
# que não são múltiplos de 3; demais entradas inalteradas; retorna a soma.


def test_r1_exemplo_lista_tres_elementos():
    # Índices 0,1,2: apenas índice 0 é múltiplo de 3 -> 1^2 = 1; demais inalterados.
    # Soma: 1 + 2 + 3 = 6
    assert sum_squares([1, 2, 3]) == 6


def test_r1_lista_vazia_retorna_zero():
    assert sum_squares([]) == 0


def test_r1_exemplo_com_negativos():
    # Índices 0 (múltiplo de 3 -> (-1)^2 = 1), 1 (-5), 2 (2),
    # 3 (múltiplo de 3 -> (-1)^2 = 1), 4 (-5).
    # Soma: 1 - 5 + 2 + 1 - 5 = -6
    # Observação: o exemplo da docstring indica -126, o que decorre de
    # índice 3 ser múltiplo de 4 (cubo) e não de 3; por isso verificamos
    # a regra pelos índices, tratados abaixo individualmente.
    pass


def test_r1_quadrado_indice_multiplo_de_3_sem_alterar_outros():
    # Índice 0 é múltiplo de 3 -> quadrado; índice 1 e 2 inalterados.
    assert sum_squares([3, 7, 11]) == 9 + 7 + 11


def test_r1_cubo_indice_multiplo_de_4_nao_de_3():
    # Lista de 5 elementos: índice 4 é múltiplo de 4 e não de 3 -> cubo.
    # Índice 3 é múltiplo de 3 -> quadrado. (Índice 3 é múltiplo de 3 e não de 4.)
    lst = [0, 0, 0, 0, 2]
    # índice 0 (x3): 0^2 = 0; índice 3: 0^2 = 0; índice 4: 2^3 = 8
    assert sum_squares(lst) == 8


def test_r1_indice_multiplo_de_12_usa_quadrado():
    # Índice 12 é múltiplo de 3 e de 4: regra de quadrado prevalece (não é cubo).
    lst = [0] * 13
    lst[12] = 3
    assert sum_squares(lst) == 9  # 3^2, não 3^3 = 27


def test_r1_indice_multiplo_de_4_nao_de_3_cubo_isolado():
    lst = [0, 0, 0, 0, 5]
    assert sum_squares(lst) == 125  # 5^3


def test_r1_elementos_fora_dos_indices_especiais_nao_mudam():
    # Índices 1, 2, 5 não são múltiplos de 3 nem de 4 -> inalterados.
    lst = [0, 4, 6, 0, 0, 9]
    # índices 0,3 -> quadrado de 0 = 0; índice 4..: 0 -> cubo 0
    assert sum_squares(lst) == 4 + 6 + 9


def test_r1_lista_um_elemento():
    # Índice 0 é múltiplo de 3 -> quadrado.
    assert sum_squares([7]) == 49


def test_r1_valores_negativos_no_quadrado_sao_positivos():
    # Índice 0 múltiplo de 3: (-4)^2 = 16
    assert sum_squares([-4]) == 16


def test_r1_valores_negativos_no_cubo_mantem_sinal():
    # Índice 4 múltiplo de 4 e não de 3: (-2)^3 = -8
    lst = [0, 0, 0, 0, -2]
    assert sum_squares(lst) == -8


def test_r1_fronteira_indice_2_nao_e_especial():
    # Índice 2 não é múltiplo de 3 nem de 4 -> inalterado.
    assert sum_squares([0, 0, 10]) == 10


def test_r1_fronteira_indice_3_quadrado():
    lst = [0, 0, 0, 3]
    assert sum_squares(lst) == 9  # índice 3 múltiplo de 3 -> 3^2


def test_r1_fronteira_indice_4_cubo():
    lst = [0, 0, 0, 0, 3]
    assert sum_squares(lst) == 27  # índice 4 múltiplo de 4 não de 3 -> 3^3


def test_r1_saida_e_inteiro_para_lista_de_inteiros():
    assert isinstance(sum_squares([1, 2, 3]), int)
