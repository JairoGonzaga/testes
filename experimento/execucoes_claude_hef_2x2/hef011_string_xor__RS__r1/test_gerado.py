import pytest
from alvo import string_xor


# R1 — XOR binário bit a bit de duas strings de 0s e 1s, retornando string.


def test_r1_exemplo_da_docstring():
    assert string_xor('010', '110') == '100'


def test_r1_ambos_zeros_retorna_zero():
    assert string_xor('0', '0') == '0'


def test_r1_ambos_uns_retorna_zero():
    assert string_xor('1', '1') == '0'


def test_r1_zero_e_um_retorna_um():
    assert string_xor('0', '1') == '1'


def test_r1_um_e_zero_retorna_um():
    assert string_xor('1', '0') == '1'


def test_r1_todos_os_pares_de_bits_de_um_caractere():
    casos = [('0', '0', '0'), ('0', '1', '1'), ('1', '0', '1'), ('1', '1', '0')]
    for a, b, esperado in casos:
        assert string_xor(a, b) == esperado


def test_r1_strings_identicas_resultam_em_zeros():
    assert string_xor('101101', '101101') == '000000'


def test_r1_strings_complementares_resultam_em_uns():
    assert string_xor('0000', '1111') == '1111'


def test_r1_strings_com_todos_zeros():
    assert string_xor('0000', '0000') == '0000'


def test_r1_strings_com_todos_uns():
    assert string_xor('1111', '1111') == '0000'


def test_r1_xor_bit_a_bit_posicao_por_posicao():
    assert string_xor('1100', '1010') == '0110'


def test_r1_primeiro_bit_diferente_demais_bits_iguais():
    assert string_xor('1000', '0000') == '1000'


def test_r1_ultimo_bit_diferente_demais_bits_iguais():
    assert string_xor('0000', '0001') == '0001'


def test_r1_resultado_e_str():
    assert isinstance(string_xor('01', '10'), str)


def test_r1_resultado_usa_apenas_zero_e_um():
    resultado = string_xor('110011', '101010')
    assert set(resultado) <= {'0', '1'}


def test_r1_xor_e_comutativo():
    assert string_xor('0110', '1011') == string_xor('1011', '0110')


def test_r1_xor_com_mesma_string_duas_vezes_e_zero():
    assert string_xor('1011001', '1011001') == '0' * 7


def test_r1_xor_com_zeros_e_identidade():
    assert string_xor('10110', '00000') == '10110'


def test_r1_resultado_tem_tamanho_do_menor_input_zip_trunca():
    # O código usa zip(), então o resultado tem o comprimento do menor input.
    assert string_xor('1111', '10') == '01'
    assert string_xor('10', '1111') == '01'


def test_r1_primeira_string_vazia_retorna_vazio():
    assert string_xor('', '1010') == ''


def test_r1_segunda_string_vazia_retorna_vazio():
    assert string_xor('1010', '') == ''


def test_r1_ambas_strings_vazias_retornam_vazio():
    assert string_xor('', '') == ''


def test_r1_entrada_longa():
    a = '10' * 500
    b = '01' * 500
    assert string_xor(a, b) == '1' * 1000


def test_r1_entrada_longa_identica_resulta_em_zeros():
    a = '1' * 1000
    assert string_xor(a, a) == '0' * 1000


def test_r1_entradas_com_caracteres_invalidos_seguem_comportamento_atual():
    # Caracteres fora de {'0','1'} caem no ramo else (diferentes => '1').
    assert string_xor('2', '2') == '0'
    assert string_xor('2', '0') == '1'
    assert string_xor('a', 'b') == '1'
    assert string_xor('a', 'a') == '0'


def test_r1_entradas_nao_str_levantam_erro():
    with pytest.raises(TypeError):
        string_xor(None, '1')
    with pytest.raises(TypeError):
        string_xor('1', None)
    with pytest.raises(TypeError):
        string_xor(101, '101')
