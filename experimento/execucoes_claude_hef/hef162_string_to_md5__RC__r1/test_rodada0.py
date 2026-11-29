import hashlib

import pytest

from alvo import string_to_md5


# R1 - Hash MD5 hexadecimal de 'text'; string vazia retorna None.


def test_r1_exemplo_da_docstring_hello_world():
    assert string_to_md5('Hello world') == '3e25960a79dbc69b674cd4ec67a72c62'


def test_r1_string_vazia_retorna_none():
    assert string_to_md5('') is None


def test_r1_retorno_e_none_exatamente_para_string_vazia():
    assert string_to_md5('') is None
    assert string_to_md5('') is not ''


def test_r1_string_um_caractere_nao_vazio_retorna_hash():
    assert string_to_md5('a') == '0cc175b9c0f1b6a831c399e269772661'


def test_r1_string_um_espaco_nao_e_vazia():
    # ' ' é truthy: deve gerar hash, não None
    assert string_to_md5(' ') == '7215ee9c7d9dc229d2921a40e899ec5f'
    assert string_to_md5(' ') is not None


def test_r1_string_com_apenas_zero_e_truthy():
    # '0' é string não vazia, portanto truthy
    assert string_to_md5('0') == 'cfcd208495d565ef66e7dff9f98764da'


def test_r1_retorno_e_string_hexadecimal_de_32_caracteres():
    resultado = string_to_md5('Hello world')
    assert isinstance(resultado, str)
    assert len(resultado) == 32
    assert all(c in '0123456789abcdef' for c in resultado)


def test_r1_retorno_e_minusculo():
    resultado = string_to_md5('Hello world')
    assert resultado == resultado.lower()


def test_r1_resultado_igual_ao_hexdigest_do_hashlib_md5():
    texto = 'Hello world'
    esperado = hashlib.md5(texto.encode('ascii')).hexdigest()
    assert string_to_md5(texto) == esperado


def test_r1_hash_deterministico_entre_chamadas():
    assert string_to_md5('abc') == string_to_md5('abc')


def test_r1_entradas_diferentes_geram_hashes_diferentes():
    assert string_to_md5('abc') != string_to_md5('abd')


def test_r1_diferenca_de_maiusculas_altera_hash():
    assert string_to_md5('Hello') != string_to_md5('hello')


def test_r1_string_com_espacos_internos_preservados():
    assert string_to_md5('a b') == hashlib.md5(b'a b').hexdigest()
    assert string_to_md5('a b') != string_to_md5('ab')


def test_r1_string_ascii_longa():
    texto = 'x' * 10000
    assert string_to_md5(texto) == hashlib.md5(texto.encode('ascii')).hexdigest()


def test_r1_string_com_newline_e_tab():
    assert string_to_md5('linha1\nlinha2\tfim') == hashlib.md5(
        'linha1\nlinha2\tfim'.encode('ascii')
    ).hexdigest()


def test_r1_caractere_nao_ascii_levanta_unicode_encode_error():
    # Código usa encode('ascii'): caracteres fora do ASCII devem falhar.
    with pytest.raises(UnicodeEncodeError):
        string_to_md5('ção')


def test_r1_caractere_unicode_unico_levanta_erro():
    with pytest.raises(UnicodeEncodeError):
        string_to_md5('é')


def test_r1_entrada_none_levanta_attribute_error():
    # None é falsy, mas não possui .encode; o código tenta text.encode
    # apenas quando text é truthy, logo None retorna None sem erro.
    assert string_to_md5(None) is None


def test_r1_entrada_inteiro_levanta_attribute_error():
    # int é truthy para valores não zero e não possui .encode
    with pytest.raises(AttributeError):
        string_to_md5(123)


def test_r1_entrada_inteiro_zero_retorna_none():
    # 0 é falsy: retorna None sem chamar encode
    assert string_to_md5(0) is None


def test_r1_entrada_lista_nao_vazia_levanta_attribute_error():
    with pytest.raises(AttributeError):
        string_to_md5(['a'])


def test_r1_entrada_lista_vazia_retorna_none():
    assert string_to_md5([]) is None


def test_r1_entrada_bytes_nao_vazios_levanta_attribute_error():
    # bytes não possui método encode
    with pytest.raises(AttributeError):
        string_to_md5(b'Hello world')
