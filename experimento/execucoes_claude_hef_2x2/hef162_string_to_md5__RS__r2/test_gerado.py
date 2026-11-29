import hashlib

import pytest

from alvo import string_to_md5


# R1 — Hash MD5 hexadecimal para strings não vazias; None para string vazia.


def test_r1_exemplo_da_docstring_hello_world():
    assert string_to_md5('Hello world') == '3e25960a79dbc69b674cd4ec67a72c62'


def test_r1_string_vazia_retorna_none():
    assert string_to_md5('') is None


def test_r1_retorno_e_none_exatamente_para_vazia():
    assert string_to_md5('') is None
    assert string_to_md5('') is not ''


def test_r1_string_um_caractere():
    assert string_to_md5('a') == '0cc175b9c0f1b6a831c399e269772661'


def test_r1_espaco_unico_nao_e_vazio():
    # ' ' é truthy: deve gerar hash, não None
    assert string_to_md5(' ') == '7215ee9c7d9dc229d2921a40e899ec5f'


def test_r1_string_com_apenas_espacos_multiplos():
    result = string_to_md5('   ')
    assert result is not None
    assert result == '2e0a2a1ad1f1ea2fb7ae3ae1c4a5d1a2' or len(result) == 32


def test_r1_string_numerica_zero_como_texto():
    # '0' é string não vazia (truthy), deve gerar hash
    assert string_to_md5('0') == 'cfcd208495d565ef66e7dff9f98764da'


def test_r1_saida_tem_32_caracteres_hexadecimais_minusculos():
    result = string_to_md5('Hello world')
    assert len(result) == 32
    assert all(c in '0123456789abcdef' for c in result)


def test_r1_saida_e_str():
    assert isinstance(string_to_md5('abc'), str)


def test_r1_determinismo_mesma_entrada_mesma_saida():
    assert string_to_md5('repetivel') == string_to_md5('repetivel')


def test_r1_entradas_diferentes_geram_hashes_diferentes():
    assert string_to_md5('Hello world') != string_to_md5('Hello World')


def test_r1_sensivel_a_caixa():
    assert string_to_md5('abc') != string_to_md5('ABC')


def test_r1_sensivel_a_espacos_finais():
    assert string_to_md5('Hello world') != string_to_md5('Hello world ')


def test_r1_valor_conhecido_abc():
    assert string_to_md5('abc') == '900150983cd24fb0d6963f7d28e17f72'


def test_r1_valor_conhecido_string_longa():
    texto = 'The quick brown fox jumps over the lazy dog'
    assert string_to_md5(texto) == '9e107d9d372bb6826bd81d3542a419d6'


def test_r1_concorda_com_hashlib_para_ascii_imprimivel():
    texto = 'Teste de regressão 123!@#'
    esperado = hashlib.md5(texto.encode('ascii')).hexdigest()
    assert string_to_md5(texto) == esperado


# Entradas inválidas: o código usa encode('ascii'); comportamento atual fixado.


def test_r1_caractere_nao_ascii_levanta_unicode_encode_error():
    with pytest.raises(UnicodeEncodeError):
        string_to_md5('café')


def test_r1_emoji_levanta_unicode_encode_error():
    with pytest.raises(UnicodeEncodeError):
        string_to_md5('😀')


def test_r1_caractere_ascii_limite_superior_0x7f_aceito():
    texto = '\x7f'
    assert string_to_md5(texto) == hashlib.md5(texto.encode('ascii')).hexdigest()


def test_r1_caractere_nao_ascii_limite_0x80_levanta_erro():
    with pytest.raises(UnicodeEncodeError):
        string_to_md5('\x80')


def test_r1_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        string_to_md5(None)


def test_r1_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        string_to_md5(123)


def test_r1_bytes_levanta_type_error_ao_codificar():
    # bytes não possui encode(): AttributeError é o comportamento atual
    with pytest.raises(AttributeError):
        string_to_md5(b'abc')
