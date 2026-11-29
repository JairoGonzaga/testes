import pytest
from alvo import string_xor


# R1 — XOR binário bit a bit entre duas strings de 1s e 0s, retornando string.

def test_r1_exemplo_da_docstring():
    assert string_xor('010', '110') == '100'


def test_r1_xor_de_strings_identicas_resulta_em_zeros():
    assert string_xor('1111', '1111') == '0000'
    assert string_xor('0101', '0101') == '0000'


def test_r1_xor_com_zeros_preserva_o_outro_operando():
    assert string_xor('1010', '0000') == '1010'
    assert string_xor('0000', '1010') == '1010'


def test_r1_xor_com_todos_uns_inverte_o_operando():
    assert string_xor('1010', '1111') == '0101'
    assert string_xor('1111', '0110') == '1001'


def test_r1_xor_de_um_bit():
    assert string_xor('0', '0') == '0'
    assert string_xor('0', '1') == '1'
    assert string_xor('1', '0') == '1'
    assert string_xor('1', '1') == '0'


def test_r1_xor_comutativo():
    assert string_xor('0110', '1011') == string_xor('1011', '0110')


def test_r1_resultado_mantem_o_comprimento_das_entradas():
    assert len(string_xor('10101010', '01010101')) == 8
    assert string_xor('10101010', '01010101') == '11111111'


def test_r1_resultado_contem_apenas_zeros_e_uns():
    resultado = string_xor('110011', '101010')
    assert set(resultado) <= {'0', '1'}


def test_r1_resultado_e_do_tipo_str():
    assert isinstance(string_xor('01', '10'), str)


def test_r1_xor_com_entradas_longas():
    a = '1' * 100
    b = '0' * 100
    assert string_xor(a, b) == '1' * 100
    assert string_xor(a, a) == '0' * 100
