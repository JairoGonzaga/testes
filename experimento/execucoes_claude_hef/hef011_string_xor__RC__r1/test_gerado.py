import pytest
from alvo import string_xor


# R1 - XOR binario bit a bit entre duas strings de 0s e 1s, retorno como string.

def test_r1_exemplo_da_docstring():
    assert string_xor('010', '110') == '100'


def test_r1_ambos_bits_iguais_zero_gera_zero():
    # Caminho do if (i == j) com i == j == '0'
    assert string_xor('0', '0') == '0'


def test_r1_ambos_bits_iguais_um_gera_zero():
    # Caminho do if (i == j) com i == j == '1'
    assert string_xor('1', '1') == '0'


def test_r1_bits_diferentes_zero_um_gera_um():
    # Caminho do else (i != j)
    assert string_xor('0', '1') == '1'


def test_r1_bits_diferentes_um_zero_gera_um():
    # Caminho do else (i != j), ordem invertida
    assert string_xor('1', '0') == '1'


def test_r1_todas_combinacoes_de_um_bit():
    assert string_xor('0', '0') == '0'
    assert string_xor('0', '1') == '1'
    assert string_xor('1', '0') == '1'
    assert string_xor('1', '1') == '0'


def test_r1_strings_identicas_resultam_em_zeros():
    assert string_xor('1011', '1011') == '0000'


def test_r1_strings_complementares_resultam_em_uns():
    assert string_xor('1010', '0101') == '1111'


def test_r1_string_com_todos_zeros_preserva_outra():
    assert string_xor('0000', '1101') == '1101'


def test_r1_string_com_todos_uns_inverte_outra():
    assert string_xor('1111', '1101') == '0010'


def test_r1_ambas_strings_vazias_retornam_string_vazia():
    # Caso-limite: zip sobre sequencias vazias nao produz elementos
    assert string_xor('', '') == ''


def test_r1_resultado_e_do_tipo_str():
    resultado = string_xor('01', '10')
    assert isinstance(resultado, str)




def test_r1_entrada_com_um_bit_de_cada_lado_mesmo_comprimento():
    assert string_xor('1', '0') == '1'
    assert string_xor('0', '0') == '0'


def test_r1_entrada_longa_de_mesmo_tamanho():
    a = '1' * 64
    b = '0' * 64
    assert string_xor(a, b) == '1' * 64
    assert string_xor(a, a) == '0' * 64


def test_r1_operacao_e_comutativa():
    assert string_xor('0110', '1011') == string_xor('1011', '0110')


def test_r1_xor_com_si_mesmo_e_zero_para_qualquer_entrada():
    assert string_xor('0101', '0101') == '0000'
    assert string_xor('1', '1') == '0'


def test_r1_xor_duas_vezes_retorna_original():
    a = '10011'
    b = '01101'
    assert string_xor(string_xor(a, b), b) == a


def test_r1_entrada_com_caractere_invalido_nao_e_rejeitada_comportamento_atual():
    # O codigo atual nao valida entrada: qualquer caractere diferente de '0'
    # tratado como valor distinto de outro caractere (XOR por igualdade).
    assert string_xor('2', '2') == '0'
    assert string_xor('2', '0') == '1'
    assert string_xor('a', 'b') == '1'
