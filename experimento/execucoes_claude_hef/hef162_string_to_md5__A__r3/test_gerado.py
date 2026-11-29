import pytest
from alvo import string_to_md5


# R1: retorna o hash MD5 (hexadecimal, minúsculo) da string recebida
def test_r1_hello_world_hash_conhecido():
    assert string_to_md5('Hello world') == '3e25960a79dbc69b674cd4ec67a72c62'


# R1: a saída é uma string hexadecimal de 32 caracteres
def test_r1_saida_tem_32_caracteres_hexadecimais():
    resultado = string_to_md5('Hello world')
    assert isinstance(resultado, str)
    assert len(resultado) == 32
    assert all(c in '0123456789abcdef' for c in resultado)


# R1: a mesma entrada produz sempre o mesmo hash (determinístico)
def test_r1_entrada_igual_produz_saida_igual():
    assert string_to_md5('abc') == string_to_md5('abc')


# R1: entradas diferentes produzem hashes diferentes
def test_r1_entradas_diferentes_produzem_hashes_diferentes():
    assert string_to_md5('Hello world') != string_to_md5('Hello World')


# R1: valor-limite — string de um único caractere
def test_r1_string_de_um_caractere():
    assert string_to_md5('a') == '0cc175b9c0f1b6a831c399e269772661'


# R1: espaço em branco não é string vazia; deve ser hasheado normalmente
def test_r1_string_somente_com_espaco_nao_retorna_none():
    resultado = string_to_md5(' ')
    assert resultado is not None
    assert resultado == '7215ee9c7d9dc229d2921a40e899ec5f'


# R1: caracteres não ASCII (unicode) são hasheados
def test_r1_caracteres_unicode_sao_hasheados():
    resultado = string_to_md5('áé')
    assert isinstance(resultado, str)
    assert len(resultado) == 32


# R1: se 'text' for string vazia, deve retornar None
def test_r1_string_vazia_retorna_none():
    assert string_to_md5('') is None
