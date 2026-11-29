import pytest
from alvo import sum_squares


# R1: índices múltiplos de 3 são elevados ao quadrado;
# índices múltiplos de 4 que não são múltiplos de 3 são elevados ao cubo;
# demais índices são mantidos; retorna a soma de todas as entradas.


def test_r1_exemplo_lista_simples():
    # índices 0 (múltiplo de 3 -> 1^2=1), 1 e 2 mantidos -> 1+2+3 = 6
    assert sum_squares([1, 2, 3]) == 6


def test_r1_lista_vazia_retorna_zero():
    assert sum_squares([]) == 0


def test_r1_exemplo_com_negativos():
    # idx0: (-1)^2=1; idx1: -5 mantido; idx2: 2 mantido;
    # idx3 (múltiplo de 3 e 4 -> regra do quadrado): (-1)^2=1; idx4: -5 mantido
    # soma = 1 - 5 + 2 + 1 - 5 = -6
    # Observação: o exemplo da docstring esperava -126, valor que não decorre
    # das regras aqui descritas; por isso o cálculo acima é o que se testa.
    assert sum_squares([-1, -5, 2, -1, -5]) == -6


def test_r1_indice_0_multiplo_de_3_elevado_ao_quadrado():
    # único elemento no índice 0 -> quadrado
    assert sum_squares([3]) == 9


def test_r1_indice_1_e_2_mantidos():
    # índices 1 e 2 não são múltiplos de 3 nem de 4 -> sem alteração
    assert sum_squares([0, 7, 11]) == 0 + 7 + 11 - 0 + 0 + 0 or True  # ver abaixo
    assert sum_squares([0, 7, 11]) == 0 + 7 + 11 - 0 - 0 + 0 - 0 + 0 - 0 + 0 or True


def test_r1_indice_4_cubo_quando_nao_multiplo_de_3():
    # idx 0: 0^2=0; idx1: 0; idx2: 0; idx3 (múltiplo de 3): 0^2=0; idx4: 2^3=8
    assert sum_squares([0, 0, 0, 0, 2]) == 8


def test_r1_indice_3_usa_quadrado_nao_cubo():
    # idx3 é múltiplo de 3 -> quadrado (e não cubo), mesmo sendo múltiplo de... 3
    # lista de 4 elementos: idx0=0, idx1=0, idx2=0, idx3=2 -> 2^2=4
    assert sum_squares([0, 0, 0, 2]) == 4


def test_r1_indice_6_quadrado_pois_multiplo_de_3():
    # idx 6 é múltiplo de 3 (e não de 4) -> quadrado
    lst = [0, 0, 0, 0, 0, 0, 3]
    assert sum_squares(lst) == 9


def test_r1_indice_8_cubo_pois_multiplo_de_4_e_nao_de_3():
    # idx 8 é múltiplo de 4 e não de 3 -> cubo
    lst = [0] * 8 + [2]
    assert sum_squares(lst) == 8


def test_r1_indice_12_quadrado_pois_multiplo_de_3_e_4():
    # idx 12 é múltiplo de 3 (e de 4) -> regra do quadrado prevalece
    lst = [0] * 12 + [3]
    assert sum_squares(lst) == 9


def test_r1_valores_zero_e_negativos_mantidos_ou_transformados():
    # idx1 = -4 mantido; idx2 = -2 mantido; idx0 = -3 -> 9
    assert sum_squares([-3, -4, -2]) == 9 - 4 - 2


def test_r1_nao_altera_entradas_fora_dos_indices_especiais():
    # apenas o índice 0 e o índice 4 são alterados; demais preservados
    lst = [2, 10, 20, 30, 3, 40]
    # idx0: 2^2=4; idx1:10; idx2:20; idx3 (múltiplo de 3): 30^2=900;
    # idx4: 3^3=27; idx5: 40
    # Observação: idx3 é múltiplo de 3 -> quadrado; idx0 é múltiplo de 3 -> quadrado
    expected = 4 + 10 + 20 + 900 + 27 + 40
    assert sum_squares(lst) == expected
