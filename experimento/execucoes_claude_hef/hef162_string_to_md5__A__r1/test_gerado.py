import pytest
from alvo import string_to_md5


# R1 — Retorna o hash MD5 (hexadecimal) da string recebida.
def test_r1_hello_world_hash_exemplo_da_docstring():
    assert string_to_md5('Hello world') == '3e25960a79dbc69b674cd4ec67a72c62'


# R1 — Retorna o hash MD5 hexadecimal de uma string de um único caractere.
def test_r1_caractere_unico_retorna_hash_md5():
    assert string_to_md5('a') == '0cc175b9c0f1b6a831c399e269772661'


# R1 — O resultado é uma string hexadecimal de 32 caracteres (tamanho do MD5).
def test_r1_resultado_tem_32_caracteres_hexadecimais():
    resultado = string_to_md5('qualquer texto')
    assert isinstance(resultado, str)
    assert len(resultado) == 32
    assert all(c in '0123456789abcdef' for c in resultado)


# R1 — A mesma entrada produz sempre o mesmo hash (determinismo).
def test_r1_mesma_entrada_produz_mesmo_hash():
    assert string_to_md5('Hello world') == string_to_md5('Hello world')


# R1 — Entradas diferentes produzem hashes diferentes.
def test_r1_entradas_diferentes_produzem_hashes_diferentes():
    assert string_to_md5('Hello world') != string_to_md5('Hello World')


# R1 — Espaços em branco fazem parte da entrada e alteram o hash.
def test_r1_espacos_fazem_parte_da_entrada():
    assert string_to_md5(' ') is not None
    assert string_to_md5(' ') != string_to_md5('')
    assert string_to_md5('a b') != string_to_md5('ab')


# R1 — Strings com caracteres não ASCII (acentos) são aceitas e produzem hash de 32 caracteres.
def test_r1_caracteres_nao_ascii_produzem_hash_valido():
    resultado = string_to_md5('ação')
    assert isinstance(resultado, str)
    assert len(resultado) == 32


# R1 — Uma string com apenas espaços não é tratada como vazia: retorna hash.
def test_r1_string_apenas_com_espacos_nao_retorna_none():
    assert string_to_md5('   ') is not None


# R1 — Se 'text' for uma string vazia, deve retornar None.
def test_r1_string_vazia_retorna_none():
    assert string_to_md5('') is None
