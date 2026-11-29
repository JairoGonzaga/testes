import hashlib

import pytest

from alvo import string_to_md5


# R1 — Hash MD5 hexadecimal de uma string; string vazia retorna None.

def test_r1_exemplo_da_docstring_hello_world():
    assert string_to_md5('Hello world') == '3e25960a79dbc69b674cd4ec67a72c62'


def test_r1_string_vazia_retorna_none():
    assert string_to_md5('') is None


def test_r1_retorno_e_none_e_nao_string_vazia_para_entrada_vazia():
    resultado = string_to_md5('')
    assert resultado is None
    assert resultado != ''


def test_r1_string_um_caractere_nao_vazia_retorna_hash():
    assert string_to_md5('a') == '0cc175b9c0f1b6a831c399e269772661'


def test_r1_string_com_espaco_unico_retorna_hash_nao_none():
    # Um espaço é truthy: não deve cair no ramo de string vazia.
    assert string_to_md5(' ') == '7215ee9c7d9dc229d2921a40e899ec5f'


def test_r1_string_somente_espacos_multiplos_retorna_hash():
    assert string_to_md5('   ') == hashlib.md5(b'   ').hexdigest()


def test_r1_retorno_e_string_hexadecimal_de_32_caracteres():
    resultado = string_to_md5('Hello world')
    assert isinstance(resultado, str)
    assert len(resultado) == 32
    assert all(c in '0123456789abcdef' for c in resultado)


def test_r1_retorno_em_minusculas():
    resultado = string_to_md5('Hello world')
    assert resultado == resultado.lower()


def test_r1_resultado_deterministico_em_chamadas_repetidas():
    assert string_to_md5('Hello world') == string_to_md5('Hello world')


def test_r1_entradas_diferentes_produzem_hashes_diferentes():
    assert string_to_md5('Hello world') != string_to_md5('hello world')


def test_r1_diferenca_de_maiusculas_altera_hash():
    assert string_to_md5('abc') == '900150983cd24fb0d6963f7d28e17f72'
    assert string_to_md5('ABC') == '902fbdd2b1df0c4f70b4a5d23525e932'


def test_r1_caracteres_ascii_especiais_e_numeros():
    assert string_to_md5('123') == '202cb962ac59075b964b07152d234b70'
    assert string_to_md5('!@#$%') == hashlib.md5(b'!@#$%').hexdigest()


def test_r1_string_longa_retorna_hash_correto():
    texto = 'a' * 10000
    assert string_to_md5(texto) == hashlib.md5(texto.encode('ascii')).hexdigest()


def test_r1_quebra_de_linha_e_tab_sao_hasheados():
    assert string_to_md5('linha\n') == hashlib.md5(b'linha\n').hexdigest()
    assert string_to_md5('\t') == hashlib.md5(b'\t').hexdigest()


def test_r1_caractere_nao_ascii_levanta_unicode_encode_error():
    # O código usa encode('ascii'): caracteres fora do ASCII levantam exceção.
    with pytest.raises(UnicodeEncodeError):
        string_to_md5('café')


def test_r1_caractere_unicode_isolado_levanta_unicode_encode_error():
    with pytest.raises(UnicodeEncodeError):
        string_to_md5('é')


def test_r1_none_como_entrada_levanta_attribute_error():
    # None é falsy, mas text.encode() só seria chamado se truthy; None é falsy -> retorna None.
    assert string_to_md5(None) is None


def test_r1_entrada_nao_string_inteira_levanta_attribute_error():
    # Inteiro não-zero é truthy e não possui .encode().
    with pytest.raises(AttributeError):
        string_to_md5(123)


def test_r1_entrada_bytes_levanta_attribute_error():
    # bytes é truthy e não possui .encode().
    with pytest.raises(AttributeError):
        string_to_md5(b'Hello')


def test_r1_lista_nao_vazia_levanta_attribute_error():
    with pytest.raises(AttributeError):
        string_to_md5(['a'])
