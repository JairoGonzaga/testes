import pytest
from alvo import string_xor


# R1 — XOR binário bit a bit entre duas strings de '0' e '1', retornando string

def test_r1_exemplo_da_docstring():
    assert string_xor('010', '110') == '100'


def test_r1_xor_de_strings_iguais_resulta_em_zeros():
    assert string_xor('1010', '1010') == '0000'


def test_r1_xor_com_zeros_preserva_o_outro_operando():
    assert string_xor('0000', '1011') == '1011'
    assert string_xor('1011', '0000') == '1011'


def test_r1_xor_com_todos_uns_inverte_bits():
    assert string_xor('1111', '0000') == '1111'
    assert string_xor('1010', '1111') == '0101'


def test_r1_xor_e_comutativo():
    assert string_xor('1100', '0101') == string_xor('0101', '1100')


def test_r1_resultado_tem_apenas_zeros_e_uns():
    resultado = string_xor('110011', '101010')
    assert set(resultado) <= {'0', '1'}


def test_r1_resultado_possui_mesmo_comprimento_das_entradas():
    assert len(string_xor('10101', '01010')) == 5


def test_r1_bit_a_bit_um_unico_caractere():
    assert string_xor('0', '0') == '0'
    assert string_xor('0', '1') == '1'
    assert string_xor('1', '0') == '1'
    assert string_xor('1', '1') == '0'


def test_r1_resultado_e_do_tipo_str():
    assert isinstance(string_xor('01', '10'), str)
