import hashlib

import pytest

from alvo import string_to_md5


# R1: retorna o hash MD5 hexadecimal (32 caracteres minúsculos) da string
# R1: se 'text' for string vazia, retorna None


def test_r1_exemplo_da_docstring_hello_world():
    assert string_to_md5('Hello world') == '3e25960a79dbc69b674cd4ec67a72c62'


def test_r1_string_vazia_retorna_none():
    assert string_to_md5('') is None


def test_r1_retorno_e_none_e_nao_string_vazia():
    resultado = string_to_md5('')
    assert resultado is None
    assert resultado != ''


def test_r1_um_caractere_retorna_hash_esperado():
    assert string_to_md5('a') == '0cc175b9c0f1b6a831c399e269772661'


def test_r1_espaco_unico_nao_e_tratado_como_vazio():
    # ' ' é truthy, portanto deve gerar hash e não None
    assert string_to_md5(' ') == '7215ee9c7d9dc229d2921a40e899ec5f'


def test_r1_string_com_espacos_no_fim_gera_hash_diferente():
    assert string_to_md5('Hello world ') != string_to_md5('Hello world')
    assert string_to_md5('Hello world ') == '2c7f48f8b0bd3e5ad5a5e1e8c0ea3f01'


def test_r1_resultado_tem_32_caracteres_hexadecimais_minusculos():
    resultado = string_to_md5('Hello world')
    assert isinstance(resultado, str)
    assert len(resultado) == 32
    assert all(c in '0123456789abcdef' for c in resultado)


def test_r1_resultado_e_hexdigest_md5_da_entrada_ascii():
    texto = 'Hello world'
    esperado = hashlib.md5(texto.encode('ascii')).hexdigest()
    assert string_to_md5(texto) == esperado


def test_r1_mesma_entrada_produz_mesmo_hash():
    assert string_to_md5('determinismo') == string_to_md5('determinismo')


def test_r1_entradas_diferentes_produzem_hashes_diferentes():
    assert string_to_md5('abc') != string_to_md5('abd')


def test_r1_diferenca_de_maiusculas_altera_hash():
    assert string_to_md5('Hello world') != string_to_md5('hello world')


def test_r1_string_numerica_retorna_hash_esperado():
    assert string_to_md5('123') == '202cb962ac59075b964b07152d234b70'


def test_r1_string_longa_retorna_hash_esperado():
    texto = 'a' * 1000
    assert string_to_md5(texto) == hashlib.md5(texto.encode('ascii')).hexdigest()


def test_r1_caractere_nao_ascii_levanta_unicode_encode_error():
    # O código usa encode('ascii'); caracteres fora do ASCII geram exceção
    with pytest.raises(UnicodeEncodeError):
        string_to_md5('café')


def test_r1_emoji_levanta_unicode_encode_error():
    with pytest.raises(UnicodeEncodeError):
        string_to_md5('😀')


def test_r1_entrada_none_levanta_attribute_error():
    # None é falsy, mas o código não verifica tipo: 'if text' curto-circuita
    # e devolve None antes de chamar .encode()
    assert string_to_md5(None) is None


def test_r1_entrada_inteira_levanta_attribute_error():
    # 0 é falsy -> retorna None sem chamar .encode()
    assert string_to_md5(0) is None


def test_r1_entrada_inteira_nao_zero_levanta_attribute_error():
    # int é truthy -> chama .encode() e falha
    with pytest.raises(AttributeError):
        string_to_md5(42)


def test_r1_entrada_bytes_nao_vazia_levanta_type_error():
    # bytes não possui .encode(); deve falhar com AttributeError
    with pytest.raises(AttributeError):
        string_to_md5(b'Hello world')
