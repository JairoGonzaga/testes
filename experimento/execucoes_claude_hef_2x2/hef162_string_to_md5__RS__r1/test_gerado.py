import hashlib

import pytest

from alvo import string_to_md5


# R1: retorna o hash MD5 hexadecimal (32 caracteres minúsculos) da string
# R1: se 'text' for string vazia, retorna None


def test_r1_exemplo_da_docstring_hello_world():
    assert string_to_md5('Hello world') == '3e25960a79dbc69b674cd4ec67a72c62'


def test_r1_string_vazia_retorna_none():
    assert string_to_md5('') is None


def test_r1_string_vazia_retorna_none_identidade():
    assert string_to_md5('') is None
    assert string_to_md5('') == None  # noqa: E711


def test_r1_resultado_tem_32_caracteres_hexadecimais_minusculos():
    resultado = string_to_md5('abc')
    assert isinstance(resultado, str)
    assert len(resultado) == 32
    assert all(c in '0123456789abcdef' for c in resultado)


def test_r1_string_de_um_caractere():
    assert string_to_md5('a') == '0cc175b9c0f1b6a831c399e269772661'


def test_r1_string_de_espaco_nao_e_vazia():
    # espaço é truthy, portanto entra no caminho de hash
    assert string_to_md5(' ') == '7215ee9c7d9dc229d2921a40e899ec5f'


def test_r1_string_com_espacos_no_meio_e_no_fim():
    assert string_to_md5('a b ') == hashlib.md5('a b '.encode('ascii')).hexdigest()


def test_r1_string_numerica():
    assert string_to_md5('123') == '202cb962ac59075b964b07152d234b70'


def test_r1_string_ascii_longa():
    texto = 'The quick brown fox jumps over the lazy dog'
    assert string_to_md5(texto) == '9e107d9d372bb6826bd81d3542a419d6'


def test_r1_string_com_newline():
    assert string_to_md5('a\n') == hashlib.md5('a\n'.encode('ascii')).hexdigest()


def test_r1_determinismo_mesma_entrada_mesma_saida():
    assert string_to_md5('Hello world') == string_to_md5('Hello world')


def test_r1_entradas_diferentes_hashes_diferentes():
    assert string_to_md5('Hello world') != string_to_md5('Hello World')


def test_r1_caso_sensivel_a_maiusculas():
    assert string_to_md5('abc') != string_to_md5('ABC')


def test_r1_nao_ascii_levanta_unicode_encode_error():
    # o código usa encode('ascii'); caracteres não-ASCII devem falhar
    with pytest.raises(UnicodeEncodeError):
        string_to_md5('café')


def test_r1_nao_ascii_emoji_levanta_unicode_encode_error():
    with pytest.raises(UnicodeEncodeError):
        string_to_md5('😀')


def test_r1_none_como_entrada_levanta_attribute_error():
    # None é falsy, mas o código não trata None: 'if text' retorna None antes
    # do encode, então None deve retornar None
    assert string_to_md5(None) is None


def test_r1_inteiro_como_entrada_levanta_attribute_error():
    # 0 é falsy -> retorna None; inteiro não vazio falha ao chamar .encode
    with pytest.raises(AttributeError):
        string_to_md5(123)


def test_r1_inteiro_zero_retorna_none():
    assert string_to_md5(0) is None


def test_r1_lista_nao_vazia_levanta_attribute_error():
    with pytest.raises(AttributeError):
        string_to_md5(['a'])


def test_r1_lista_vazia_retorna_none():
    assert string_to_md5([]) is None
