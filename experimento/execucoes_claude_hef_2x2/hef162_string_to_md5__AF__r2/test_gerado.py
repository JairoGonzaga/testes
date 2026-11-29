import pytest
from alvo import string_to_md5


# R1 — Retorna o hash MD5 (hexadecimal) da string de entrada
def test_r1_hello_world_hash_exemplo_da_docstring():
    assert string_to_md5('Hello world') == '3e25960a79dbc69b674cd4ec67a72c62'


def test_r1_retorna_string_hexadecimal_de_32_caracteres():
    resultado = string_to_md5('abc')
    assert isinstance(resultado, str)
    assert len(resultado) == 32
    assert all(c in '0123456789abcdef' for c in resultado)


def test_r1_string_um_caractere():
    # MD5 de 'a' é conhecido publicamente
    assert string_to_md5('a') == '0cc175b9c0f1b6a831c399e269772661'


def test_r1_mesma_entrada_produz_mesmo_hash():
    assert string_to_md5('Hello world') == string_to_md5('Hello world')


def test_r1_entradas_diferentes_produzem_hashes_diferentes():
    assert string_to_md5('Hello world') != string_to_md5('Hello World')


def test_r1_espacos_fazem_diferenca_no_hash():
    assert string_to_md5(' ') != string_to_md5('')
    assert string_to_md5('a b') != string_to_md5('ab')


# R1 — Fronteira: string vazia retorna None
def test_r1_string_vazia_retorna_none():
    assert string_to_md5('') is None
