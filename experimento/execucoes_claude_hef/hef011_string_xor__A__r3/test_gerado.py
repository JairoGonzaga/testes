import pytest
from alvo import string_xor


# R1 — XOR binário bit a bit entre duas strings de '0' e '1',
#       retornando o resultado também como string.

def test_r1_exemplo_da_docstring():
    assert string_xor('010', '110') == '100'


def test_r1_ambos_zeros_resulta_zero():
    assert string_xor('0', '0') == '0'


def test_r1_ambos_uns_resulta_zero():
    assert string_xor('1', '1') == '0'


def test_r1_zero_e_um_resulta_um():
    assert string_xor('0', '1') == '1'


def test_r1_um_e_zero_resulta_um():
    assert string_xor('1', '0') == '1'


def test_r1_todos_bits_iguais_resulta_zeros():
    assert string_xor('1111', '1111') == '0000'


def test_r1_bits_todos_diferentes_resulta_uns():
    assert string_xor('1010', '0101') == '1111'


def test_r1_xor_com_zeros_mantem_valor():
    assert string_xor('1011', '0000') == '1011'


def test_r1_xor_com_uns_inverte_valor():
    assert string_xor('1011', '1111') == '0100'


def test_r1_resultado_preserva_comprimento_das_entradas():
    assert len(string_xor('110010', '001101')) == 6


def test_r1_resultado_contem_apenas_zeros_e_uns():
    resultado = string_xor('101101', '011011')
    assert set(resultado) <= {'0', '1'}


def test_r1_operacao_e_comutativa():
    assert string_xor('0110', '1011') == string_xor('1011', '0110')


def test_r1_xor_com_a_propria_string_resulta_zeros():
    assert string_xor('10101', '10101') == '00000'


def test_r1_xor_duas_vezes_retorna_original():
    a, b = '1100', '1010'
    assert string_xor(string_xor(a, b), b) == a


def test_r1_entradas_de_comprimento_longo():
    a = '1' * 32
    b = '0' * 32
    assert string_xor(a, b) == '1' * 32
