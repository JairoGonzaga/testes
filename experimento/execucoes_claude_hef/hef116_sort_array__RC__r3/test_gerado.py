import pytest
from alvo import sort_array


# ---------------------------------------------------------------------------
# R1 — Ordenar por quantidade de bits 1 na representação binária (crescente);
#      em caso de empate, ordenar pelo valor decimal (crescente).
# ---------------------------------------------------------------------------







def test_r1_ordena_por_contagem_de_bits_um():
    # 7 (111) tem 3 bits; 8 (1000) tem 1; 3 (11) tem 2
    assert sort_array([7, 8, 3]) == [8, 3, 7]


def test_r1_desempate_pelo_valor_decimal():
    # 3 (11), 5 (101), 6 (110) têm todos 2 bits 1 -> ordem decimal
    assert sort_array([6, 5, 3]) == [3, 5, 6]


def test_r1_mesmo_numero_de_bits_um_ordem_decimal_crescente():
    # 1, 2, 4, 8 têm um bit 1 cada
    assert sort_array([8, 4, 2, 1]) == [1, 2, 4, 8]


def test_r1_contagem_de_bits_tem_prioridade_sobre_valor():
    # 1024 (1 bit) deve vir antes de 3 (2 bits) mesmo sendo maior
    assert sort_array([3, 1024]) == [1024, 3]


# ---------------------------------------------------------------------------
# R1 — Valores-limite e casos especiais
# ---------------------------------------------------------------------------

def test_r1_lista_vazia():
    assert sort_array([]) == []


def test_r1_um_unico_elemento():
    assert sort_array([5]) == [5]


def test_r1_um_unico_elemento_zero():
    assert sort_array([0]) == [0]


def test_r1_apenas_zero():
    # zero tem 0 bits 1 (bin(0) = '0b0')
    assert sort_array([0, 0, 0]) == [0, 0, 0]


def test_r1_zero_vem_antes_de_qualquer_positivo():
    assert sort_array([1, 2, 0]) == [0, 1, 2]


def test_r1_limite_um_bit_versus_dois_bits():
    # 1 (1 bit) < 2 (1 bit) < 3 (2 bits)
    assert sort_array([3, 2, 1]) == [1, 2, 3]


def test_r1_potencias_de_dois_todas_com_um_bit():
    assert sort_array([64, 1, 16, 4, 256, 2]) == [1, 2, 4, 16, 64, 256]


def test_r1_numero_com_todos_bits_um_vai_para_o_fim_do_seu_grupo():
    # 15 (1111) tem 4 bits, deve ser o último
    assert sort_array([15, 8, 7, 1]) == [1, 8, 7, 15]


def test_r1_valores_grandes_mesma_contagem():
    # 2**20 (1 bit) e 2**10 (1 bit) -> ordem decimal
    assert sort_array([2**20, 2**10]) == [2**10, 2**20]


def test_r1_valores_grandes_contagens_diferentes():
    # 2**40 - 1 tem 40 bits 1; 2**40 tem 1 bit
    assert sort_array([2**40 - 1, 2**40]) == [2**40, 2**40 - 1]


def test_r1_elementos_duplicados_sao_mantidos():
    assert sort_array([3, 1, 3, 1]) == [1, 1, 3, 3]


def test_r1_todos_elementos_iguais_nao_negativos():
    assert sort_array([7, 7, 7]) == [7, 7, 7]


# ---------------------------------------------------------------------------
# R1 — Entradas com negativos (tratadas pelo código atual via bin())
# ---------------------------------------------------------------------------

def test_r1_negativo_unico():
    assert sort_array([-1]) == [-1]


def test_r1_negativos_com_mesma_contagem_ordem_decimal():
    # -1 -> '-0b1' (1 bit), -2 -> '-0b10' (1 bit), -4 -> '-0b100' (1 bit)
    # empate na contagem -> ordem decimal crescente: -4, -2, -1
    assert sort_array([-1, -2, -4]) == [-4, -2, -1]


def test_r1_negativo_e_positivo_mesma_contagem():
    # -1 e 1 têm 1 bit; ordem decimal: -1 < 1
    assert sort_array([1, -1]) == [-1, 1]


def test_r1_negativo_zero_fronteira():
    # -0 == 0 em Python; contagem 0
    assert sort_array([0, -1]) == [0, -1]


def test_r1_mistura_negativos_e_positivos():
    # contagens: -1->1, 1->1, 2->1, -3('-0b11')->2, 3->2
    # 1 bit: -1, 1, 2 (ordem decimal); 2 bits: -3, 3
    assert sort_array([3, -3, 2, 1, -1]) == [-1, 1, 2, -3, 3]


# ---------------------------------------------------------------------------
# Tipos de entrada e comportamento de erro
# ---------------------------------------------------------------------------

def test_r1_nao_modifica_lista_original():
    original = [3, 1, 2]
    copia = list(original)
    sort_array(original)
    assert original == copia


def test_r1_retorna_nova_lista():
    entrada = [3, 1, 2]
    resultado = sort_array(entrada)
    assert resultado is not entrada


def test_r1_aceita_tupla_e_retorna_lista():
    assert sort_array((3, 1, 2)) == [1, 2, 3]


def test_r1_entrada_com_float_levanta_erro():
    # bin() não aceita float -> TypeError
    with pytest.raises(TypeError):
        sort_array([1.0, 2.0])


def test_r1_entrada_com_string_levanta_erro():
    with pytest.raises(TypeError):
        sort_array(["1", "2"])


def test_r1_none_na_lista_levanta_erro():
    with pytest.raises(TypeError):
        sort_array([1, None, 2])


def test_r1_none_como_argumento_levanta_erro():
    with pytest.raises(TypeError):
        sort_array(None)
