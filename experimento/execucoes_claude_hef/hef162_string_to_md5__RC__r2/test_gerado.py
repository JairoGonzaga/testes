import hashlib

import pytest

from alvo import string_to_md5


# R1 — Hash MD5 hexadecimal de 'text'; string vazia retorna None.


def test_r1_exemplo_da_docstring_hello_world():
    assert string_to_md5('Hello world') == '3e25960a79dbc69b674cd4ec67a72c62'


def test_r1_string_vazia_retorna_none():
    assert string_to_md5('') is None


def test_r1_retorno_e_none_e_nao_string_vazia_para_vazio():
    resultado = string_to_md5('')
    assert resultado is None
    assert resultado != ''


def test_r1_string_um_caractere():
    assert string_to_md5('a') == '0cc175b9c0f1b6a831c399e269772661'


def test_r1_string_espaco_unico_nao_e_vazia():
    # ' ' é truthy, portanto deve gerar hash e não None
    assert string_to_md5(' ') == '7215ee9c7d9dc229d2921a40e899ec5f'


def test_r1_string_apenas_espacos_multiplos():
    assert string_to_md5('   ') == hashlib.md5(b'   ').hexdigest()


def test_r1_string_com_quebra_de_linha():
    assert string_to_md5('linha\n') == hashlib.md5(b'linha\n').hexdigest()


def test_r1_saida_tem_32_caracteres_hexadecimais_minusculos():
    resultado = string_to_md5('qualquer texto')
    assert isinstance(resultado, str)
    assert len(resultado) == 32
    assert all(c in '0123456789abcdef' for c in resultado)




def test_r1_entradas_diferentes_geram_hashes_diferentes():
    assert string_to_md5('abc') != string_to_md5('abd')


def test_r1_diferenca_de_caixa_altera_hash():
    assert string_to_md5('Hello') != string_to_md5('hello')
    assert string_to_md5('Hello') == '8b1a9953c4611296a827abf8c47804d7'


def test_r1_string_longa_ascii():
    texto = 'a' * 10000
    assert string_to_md5(texto) == hashlib.md5(texto.encode('ascii')).hexdigest()


def test_r1_caracteres_ascii_de_controle():
    assert string_to_md5('\x00') == hashlib.md5(b'\x00').hexdigest()
    assert string_to_md5('\t') == hashlib.md5(b'\t').hexdigest()


def test_r1_caractere_ascii_limite_127():
    assert string_to_md5('\x7f') == hashlib.md5(b'\x7f').hexdigest()


def test_r1_entrada_nao_ascii_levanta_unicodeencodeerror():
    # O código usa encode('ascii'); caracteres fora do ASCII devem falhar.
    with pytest.raises(UnicodeEncodeError):
        string_to_md5('café')


def test_r1_entrada_nao_ascii_emoji_levanta_unicodeencodeerror():
    with pytest.raises(UnicodeEncodeError):
        string_to_md5('😀')


def test_r1_primeiro_caractere_nao_ascii_levanta_erro():
    with pytest.raises(UnicodeEncodeError):
        string_to_md5('ç')


def test_r1_entrada_none_levanta_attributeerror():
    # None é falsy, então o 'if text' retorna None antes de chamar .encode
    assert string_to_md5(None) is None


def test_r1_entrada_inteiro_levanta_attributeerror():
    # 0 é falsy -> None; inteiro não-zero é truthy e chama .encode, inexistente em int
    assert string_to_md5(0) is None
    with pytest.raises(AttributeError):
        string_to_md5(42)


def test_r1_entrada_bytes_levanta_typeerror():
    # bytes não possui encode(); deve falhar com AttributeError
    with pytest.raises(AttributeError):
        string_to_md5(b'Hello world')


def test_r1_lista_nao_vazia_levanta_attributeerror():
    with pytest.raises(AttributeError):
        string_to_md5(['Hello'])


def test_r1_lista_vazia_retorna_none():
    assert string_to_md5([]) is None
