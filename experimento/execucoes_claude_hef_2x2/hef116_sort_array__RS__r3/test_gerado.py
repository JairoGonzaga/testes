import pytest
from alvo import sort_array


# ---------------------------------------------------------------------------
# R1 — Ordenação por quantidade de bits 1 (ascendente) e, em empate, por valor decimal
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_primeiro():
    assert sort_array([1, 5, 2, 3, 4]) == [1, 2, 3, 4, 5]


def test_r1_exemplo_da_docstring_negativos():
    assert sort_array([-2, -3, -4, -5, -6]) == [-6, -5, -4, -3, -2]


def test_r1_exemplo_da_docstring_com_zero():
    assert sort_array([1, 0, 2, 3, 4]) == [0, 1, 2, 3, 4]


def test_r1_lista_vazia():
    assert sort_array([]) == []


def test_r1_um_unico_elemento():
    assert sort_array([7]) == [7]


def test_r1_um_unico_elemento_zero():
    assert sort_array([0]) == [0]


def test_r1_dois_elementos_ordem_invertida_por_bits():
    # 3 (0b11, dois bits 1) deve vir depois de 4 (0b100, um bit 1)
    assert sort_array([3, 4]) == [4, 3]


def test_r1_dois_elementos_ja_ordenados():
    assert sort_array([1, 2]) == [1, 2]


def test_r1_ordena_por_quantidade_de_uns_nao_pelo_valor():
    # 15 (1111) tem 4 uns; 8 (1000) tem 1 um; 16 (10000) tem 1 um
    assert sort_array([15, 8, 16]) == [8, 16, 15]


def test_r1_empate_de_bits_desempata_por_valor_decimal_crescente():
    # 1, 2, 4, 8, 16 têm todos exatamente um bit 1
    assert sort_array([16, 8, 4, 2, 1]) == [1, 2, 4, 8, 16]


def test_r1_empate_de_bits_com_valores_proximos():
    # 3 (11), 5 (101), 6 (110) têm dois bits 1 cada
    assert sort_array([6, 5, 3]) == [3, 5, 6]


def test_r1_todos_zeros():
    assert sort_array([0, 0, 0]) == [0, 0, 0]


def test_r1_valores_repetidos_mantem_agrupamento():
    assert sort_array([3, 1, 3, 1]) == [1, 1, 3, 3]


def test_r1_potencias_de_dois_e_mais_uns():
    # 1,2,4,8 -> 1 bit; 7 -> 3 bits; 3 -> 2 bits
    assert sort_array([7, 8, 3, 4, 2, 1]) == [1, 2, 4, 8, 3, 7]


def test_r1_valores_grandes():
    # 1023 = 0b1111111111 (10 uns); 512 = 0b1000000000 (1 um); 255 = 8 uns
    assert sort_array([1023, 512, 255]) == [512, 255, 1023]


def test_r1_saida_nao_muta_lista_de_entrada_se_nova_lista():
    entrada = [5, 3, 1]
    resultado = sort_array(entrada)
    assert resultado == [1, 3, 5]
    assert resultado is not entrada


def test_r1_retorna_lista():
    assert isinstance(sort_array([3, 1, 2]), list)


# ---------------------------------------------------------------------------
# R1 — Comportamento com inteiros negativos (fixado conforme o código atual)
# bin(-x) produz '-0b...', então o [2:] mantém o sinal '-' como caractere:
# a contagem de '1' ignora o sinal e conta os bits do módulo.
# ---------------------------------------------------------------------------

def test_r1_negativos_contagem_de_uns_pelo_modulo():
    # -1 -> bin '-0b1' -> [2:] 'b1' -> 1 um; -2 -> 'b10' -> 1 um
    # -3 -> 'b11' -> 2 uns; -4 -> 'b100' -> 1 um
    assert sort_array([-3, -4, -1, -2]) == [-4, -2, -1, -3]


def test_r1_negativos_desempate_por_valor_decimal():
    # Todos com um bit 1: -1, -2, -4 -> ordem crescente por valor decimal
    assert sort_array([-1, -4, -2]) == [-4, -2, -1]


def test_r1_misto_negativos_e_positivos():
    # Contagem: 1->1, -1->1, 0->0, 3->2, -3->2
    assert sort_array([3, -3, 0, 1, -1]) == [0, -1, 1, -3, 3]


def test_r1_negativos_e_zero():
    assert sort_array([-5, 0, -1]) == [0, -1, -5]


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / tipos não suportados (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(None)


def test_r1_elemento_nao_inteiro_levanta_type_error():
    # bin() só aceita int; float deve falhar
    with pytest.raises(TypeError):
        sort_array([1, 2.5, 3])


def test_r1_elemento_string_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array([1, "2", 3])


def test_r1_elemento_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array([1, None])


def test_r1_tupla_de_entrada_retorna_lista():
    # sorted() aceita qualquer iterável; o retorno é sempre lista
    assert sort_array((3, 1, 2)) == [1, 2, 3]
