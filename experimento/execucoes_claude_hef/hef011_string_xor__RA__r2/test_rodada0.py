import pytest
from alvo import string_xor


# ---------------------------------------------------------------------------
# R1 — XOR binário bit a bit de duas strings de '0' e '1', retornando string
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo literal da docstring original
    assert string_xor('010', '110') == '100'


def test_r1_ambas_strings_identicas_resultado_zeros():
    # Caminho: i == j -> '0' para todos os bits
    assert string_xor('1111', '1111') == '0000'


def test_r1_ambas_strings_zeros_resultado_zeros():
    assert string_xor('0000', '0000') == '0000'


def test_r1_bits_diferentes_resultado_uns():
    # Caminho: i != j -> '1' para todos os bits
    assert string_xor('0000', '1111') == '1111'
    assert string_xor('1111', '0000') == '1111'


def test_r1_um_unico_bit_iguais():
    # Valor-limite: string de tamanho 1, bits iguais (ramo i == j)
    assert string_xor('0', '0') == '0'
    assert string_xor('1', '1') == '0'


def test_r1_um_unico_bit_diferentes():
    # Valor-limite: string de tamanho 1, bits diferentes (ramo i != j)
    assert string_xor('0', '1') == '1'
    assert string_xor('1', '0') == '1'


def test_r1_comutatividade_no_exemplo():
    # XOR é comutativo: string_xor(a, b) == string_xor(b, a)
    assert string_xor('010', '110') == string_xor('110', '010') == '100'


def test_r1_xor_com_zeros_preserva_entrada():
    # Propriedade: a XOR 0... == a
    assert string_xor('10110', '00000') == '10110'


def test_r1_xor_com_uns_inverte_entrada():
    # Propriedade: a XOR 1... == NOT a
    assert string_xor('10110', '11111') == '01001'


def test_r1_xor_de_string_com_ela_mesma_resulta_zeros():
    # Propriedade: a XOR a == 0...
    assert string_xor('101101', '101101') == '000000'


def test_r1_resultado_e_str():
    resultado = string_xor('101', '011')
    assert isinstance(resultado, str)


def test_r1_resultado_contem_apenas_0_e_1():
    resultado = string_xor('101101', '011010')
    assert set(resultado) <= {'0', '1'}


def test_r1_comprimento_do_resultado_igual_ao_menor_comprimento():
    # Comportamento atual: zip() trunca ao menor tamanho das entradas
    assert string_xor('1010', '11') == '01'
    assert string_xor('11', '1010') == '01'


def test_r1_entrada_a_vazia_retorna_string_vazia():
    # Caminho do zip sem iterações: a vazia
    assert string_xor('', '101') == ''


def test_r1_entrada_b_vazia_retorna_string_vazia():
    # Caminho do zip sem iterações: b vazia
    assert string_xor('101', '') == ''


def test_r1_ambas_vazias_retornam_string_vazia():
    assert string_xor('', '') == ''


def test_r1_string_longa_com_padrao_alternado():
    # Cobertura de laço com várias iterações
    a = '01' * 50
    b = '10' * 50
    assert string_xor(a, b) == '1' * 100


def test_r1_string_longa_iguais_resulta_zeros():
    a = '1' * 200
    b = '1' * 200
    assert string_xor(a, b) == '0' * 200


def test_r1_bits_diferentes_em_posicoes_intermediarias():
    # Verifica o resultado posição a posição (inclui início, meio e fim)
    assert string_xor('10101', '10001') == '00100'


def test_r1_entrada_com_caracteres_invalidos_nao_levanta_excecao():
    # Comportamento atual para entradas fora de {'0','1'}: qualquer
    # caractere diferente é tratado como "diferente" -> '1' ou '0' conforme igualdade
    assert string_xor('2', '3') == '1'
    assert string_xor('x', 'x') == '0'
    assert string_xor('a', '0') == '1'


def test_r1_entrada_com_caracteres_invalidos_iguais_resulta_zero():
    assert string_xor('2', '2') == '0'
