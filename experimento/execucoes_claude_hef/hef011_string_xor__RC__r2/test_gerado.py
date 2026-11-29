import pytest
from alvo import string_xor


# ---------------------------------------------------------------------------
# R1 — XOR binário bit a bit entre duas strings de '0' e '1',
#      retornando o resultado como string.
# ---------------------------------------------------------------------------


def test_r1_exemplo_da_docstring():
    # Exemplo literal da docstring original
    assert string_xor('010', '110') == '100'


# Caminho do if (i == j -> '0'): ambos os bits iguais a '0'
def test_r1_bits_iguais_zero_produz_zero():
    assert string_xor('0', '0') == '0'


# Caminho do if (i == j -> '0'): ambos os bits iguais a '1'
def test_r1_bits_iguais_um_produz_zero():
    assert string_xor('1', '1') == '0'


# Caminho do else (i != j -> '1'): bit de a é '0' e de b é '1'
def test_r1_bits_diferentes_zero_um_produz_um():
    assert string_xor('0', '1') == '1'


# Caminho do else (i != j -> '1'): bit de a é '1' e de b é '0'
def test_r1_bits_diferentes_um_zero_produz_um():
    assert string_xor('1', '0') == '1'


# Valores-limite: string vazia (laço zip não executa, retorno ''),
# ambas as entradas vazias
def test_r1_strings_vazias_retornam_vazio():
    assert string_xor('', '') == ''


# Retorno do laço: ''.join com todas as posições iguais
def test_r1_todas_posicoes_iguais_retorna_zeros():
    assert string_xor('1111', '1111') == '0000'


def test_r1_todas_posicoes_iguais_zeros_retorna_zeros():
    assert string_xor('0000', '0000') == '0000'


def test_r1_todas_posicoes_diferentes_retorna_uns():
    assert string_xor('0000', '1111') == '1111'


def test_r1_todas_posicoes_diferentes_inverso_retorna_uns():
    assert string_xor('1111', '0000') == '1111'


# Mistura de posições iguais e diferentes, em ordem preservada
def test_r1_mistura_preserva_ordem_das_posicoes():
    assert string_xor('1010', '0110') == '1100'


def test_r1_resultado_e_simetrico_na_ordem_dos_operandos():
    assert string_xor('0110', '1010') == string_xor('1010', '0110')


# Caso com o mesmo operando repetido: XOR de um valor com ele mesmo é zero
def test_r1_xor_com_si_mesmo_retorna_zeros():
    assert string_xor('10110', '10110') == '00000'


# Strings de comprimentos diferentes: zip trunca no menor comprimento
# (comportamento atual do código, fixado aqui)




def test_r1_comprimento_um_de_um_lado_vazio_retorna_vazio():
    assert string_xor('', '101') == ''


def test_r1_comprimento_um_de_outro_lado_vazio_retorna_vazio():
    assert string_xor('101', '') == ''


# Entradas com caracteres fora de '0'/'1': o código não os valida; qualquer
# caractere diferente de outro é tratado como bit '1' e iguais como '0'
def test_r1_caractere_invalido_igual_produz_zero():
    assert string_xor('2', '2') == '0'


def test_r1_caractere_invalido_diferente_produz_um():
    assert string_xor('2', '0') == '1'


def test_r1_caracteres_mistos_fora_do_dominio_fixa_comportamento():
    assert string_xor('a1', 'a0') == '01'


# Tipos de entrada não-string: o código depende de iteração sobre strings;
# com inteiros o zip não é iterável e deve lançar TypeError
def test_r1_entrada_inteiro_lanca_type_error():
    with pytest.raises(TypeError):
        string_xor(101, 110)


def test_r1_entrada_none_lanca_type_error():
    with pytest.raises(TypeError):
        string_xor(None, '101')


# Comprimento longo para garantir que o laço cobre muitas iterações
def test_r1_strings_longas_mantem_resultado_posicional():
    a = '01' * 50
    b = '10' * 50
    assert string_xor(a, b) == '1' * 100
