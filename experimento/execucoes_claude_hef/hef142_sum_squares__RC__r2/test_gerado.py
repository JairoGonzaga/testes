import pytest
from alvo import sum_squares


# ---------------------------------------------------------------------------
# R1: Quadrado para índices múltiplos de 3, cubo para múltiplos de 4 que não
# são múltiplos de 3, demais posições inalteradas, retorna a soma.
# ---------------------------------------------------------------------------


# --- Exemplos da especificação ---------------------------------------------

def test_r1_exemplo_lista_simples():
    # índices 0,1,2 -> 0 é múltiplo de 3 (1^2=1), 1 e 2 inalterados (2 e 3)
    assert sum_squares([1, 2, 3]) == 6


def test_r1_exemplo_lista_vazia():
    assert sum_squares([]) == 0


def test_r1_exemplo_com_negativos():
    assert sum_squares([-1, -5, 2, -1, -5]) == -126


# --- Caminhos do código ----------------------------------------------------

def test_r1_caminho_if_indice_multiplo_de_3_eleva_ao_quadrado():
    # único elemento: índice 0 (múltiplo de 3) -> 3^2 = 9
    assert sum_squares([3]) == 9


def test_r1_caminho_elif_indice_multiplo_de_4_nao_de_3_eleva_ao_cubo():
    # índice 4 é múltiplo de 4 e não de 3 -> cubo
    # lista com 5 elementos: idx0 quadrado, idx1..3 inalterados, idx4 cubo
    lst = [0, 0, 0, 0, 2]
    # idx0: 0^2=0; idx1..3: 0; idx4: 2^3=8
    assert sum_squares(lst) == 8


def test_r1_caminho_else_demais_indices_inalterados():
    # índices 1 e 2 não são múltiplos de 3 nem de 4 -> inalterados
    assert sum_squares([0, 7, 11]) == 0 + 7 + 11


def test_r1_caminho_indice_12_multiplo_de_3_e_4_usa_quadrado():
    # índice 12 é múltiplo de 3 e de 4: prevalece o quadrado (ramo if)
    lst = [0] * 13
    lst[12] = 3
    assert sum_squares(lst) == 9  # 3^2, não 3^3


def test_r1_caminho_indice_0_prevalece_quadrado_sobre_cubo():
    # índice 0 é múltiplo de 3 e de 4: quadrado
    assert sum_squares([2]) == 4


def test_r1_caminho_lista_sem_alteracoes_soma_direta():
    # apenas índices 1 e 2 (nem 3 nem 4): soma direta dos valores
    assert sum_squares([0, 5, 6]) == 11


# --- Valores-limite de índices ---------------------------------------------

@pytest.mark.parametrize("tamanho, indice_alterado", [
    (1, 0),   # idx 0: último/único elemento, múltiplo de 3
    (2, 0),   # idx 1 não alterado, idx 0 alterado
    (3, 0),   # idx 2 não alterado
    (4, 0),   # idx 3 não alterado, idx 0 quadrado
    (5, 4),   # primeiro índice cúbico
])
def test_r1_limites_de_indice_posicao_exata(tamanho, indice_alterado):
    lst = [0] * tamanho
    lst[indice_alterado] = 2
    esperado = 2 ** 2 if indice_alterado % 3 == 0 else 2 ** 3
    assert sum_squares(lst) == esperado


def test_r1_limite_indice_3_multiplo_de_3_eleva_quadrado():
    # índice 3 é múltiplo de 3 (não de 4): quadrado
    lst = [0, 0, 0, 4]
    assert sum_squares(lst) == 16


def test_r1_limite_indice_2_nao_alterado():
    # índice 2 imediatamente antes de 3: inalterado
    lst = [0, 0, 5]
    assert sum_squares(lst) == 5


def test_r1_limite_indice_7_nao_alterado():
    # 7 não é múltiplo de 3 nem de 4 -> inalterado (logo após 6, 8)
    lst = [0] * 8
    lst[7] = 9
    assert sum_squares(lst) == 9


def test_r1_limite_indice_8_multiplo_de_4_nao_de_3_cubo():
    # 8 é múltiplo de 4 e não de 3 -> cubo
    lst = [0] * 9
    lst[8] = 2
    assert sum_squares(lst) == 8


def test_r1_limite_indice_9_multiplo_de_3_quadrado():
    lst = [0] * 10
    lst[9] = 2
    assert sum_squares(lst) == 4


def test_r1_limite_indice_16_multiplo_de_4_nao_de_3_cubo():
    lst = [0] * 17
    lst[16] = 2
    assert sum_squares(lst) == 8


def test_r1_limite_indice_15_multiplo_de_3_quadrado_nao_cubo():
    # 15 é múltiplo de 3 e não de 4: quadrado
    lst = [0] * 16
    lst[15] = 2
    assert sum_squares(lst) == 4


# --- Valores-limite de conteúdo (zero, negativos, grandes) -----------------

def test_r1_valor_zero_em_todas_posicoes():
    assert sum_squares([0, 0, 0, 0, 0]) == 0


def test_r1_valor_negativo_quadrado_positivo():
    # índice 0 negativo: (-3)^2 = 9
    assert sum_squares([-3]) == 9


def test_r1_valor_negativo_cubo_mantem_sinal():
    # índice 4 negativo: (-2)^3 = -8
    lst = [0, 0, 0, 0, -2]
    assert sum_squares(lst) == -8


def test_r1_valor_negativo_nao_alterado_mantem_sinal():
    # índice 1 negativo, não alterado
    assert sum_squares([0, -7, 0]) == -7


def test_r1_valor_grande_quadrado():
    assert sum_squares([10 ** 6]) == 10 ** 12


def test_r1_valor_grande_cubo():
    lst = [0, 0, 0, 0, 10 ** 3]
    assert sum_squares(lst) == 10 ** 9


# --- Tamanhos de lista -----------------------------------------------------

def test_r1_lista_um_elemento():
    assert sum_squares([5]) == 25


def test_r1_lista_dois_elementos_ambos_inalterados_ou_quadrado():
    # idx0 quadrado, idx1 inalterado
    assert sum_squares([2, 3]) == 4 + 3


def test_r1_lista_grande_padrao_completo():
    # índices 0..11 com valores 1
    # idx múltiplos de 3 (0,3,6,9) -> 1^2 = 1 cada (4 total)
    # idx múltiplos de 4 não de 3 (4,8) -> 1^3 = 1 cada (2 total)
    # demais (1,2,5,7,10,11) -> 1 cada (6 total)
    lst = [1] * 12
    assert sum_squares(lst) == 12




# --- Entradas inválidas / tipos não tratados explicitamente ----------------

def test_r1_entrada_nao_iteravel_levanta_erro():
    # len() de um inteiro gera TypeError
    with pytest.raises(TypeError):
        sum_squares(5)


def test_r1_entrada_none_levanta_erro():
    with pytest.raises(TypeError):
        sum_squares(None)


def test_r1_elemento_nao_numerico_levanta_erro():
    # "a" ** 2 gera TypeError
    with pytest.raises(TypeError):
        sum_squares(["a"])


def test_r1_elementos_float_sao_processados():
    # código não restringe tipos: 1.5^2 = 2.25
    assert sum_squares([1.5]) == pytest.approx(2.25)


def test_r1_tupla_e_aceita():
    # a função usa apenas len() e indexação: tupla funciona
    assert sum_squares((3, 2, 1)) == 9 + 2 + 1
