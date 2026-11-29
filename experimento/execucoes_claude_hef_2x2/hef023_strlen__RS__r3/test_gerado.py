import pytest

from alvo import strlen


# R1 — Retorna o comprimento da string fornecida.


def test_r1_string_vazia_retorna_zero():
    # Exemplo da docstring: strlen('') == 0
    assert strlen('') == 0


def test_r1_string_abc_retorna_tres():
    # Exemplo da docstring: strlen('abc') == 3
    assert strlen('abc') == 3


def test_r1_um_caractere_retorna_um():
    # Valor-limite inferior não vazio
    assert strlen('a') == 1


def test_r1_string_com_espacos_conta_espacos():
    assert strlen('   ') == 3
    assert strlen('a b c') == 5


def test_r1_string_com_quebra_de_linha_conta_caractere():
    assert strlen('a\nb') == 3


def test_r1_string_com_tabulacao_conta_caractere():
    assert strlen('\t') == 1


def test_r1_string_longa_retorna_comprimento_exato():
    texto = 'x' * 1000
    assert strlen(texto) == 1000


def test_r1_caracteres_unicode_contam_como_um_codepoint():
    # len() conta code points, não bytes UTF-8
    assert strlen('ção') == 3
    assert strlen('é') == 1
    assert strlen('日本語') == 3


def test_r1_emoji_conta_como_um_codepoint():
    assert strlen('😀') == 1


def test_r1_caracteres_de_controle_nulos_contam():
    assert strlen('\x00') == 1
    assert strlen('a\x00b') == 3


def test_r1_string_com_mesmo_caractere_repetido():
    assert strlen('aaaa') == 4


def test_r1_retorno_e_do_tipo_int():
    assert isinstance(strlen(''), int)
    assert isinstance(strlen('abc'), int)


def test_r1_entrada_nao_string_levanta_type_error_para_none():
    # Entrada inválida: o código delega a len(), que levanta TypeError
    with pytest.raises(TypeError):
        strlen(None)


def test_r1_entrada_nao_string_levanta_type_error_para_inteiro():
    with pytest.raises(TypeError):
        strlen(123)


def test_r1_entrada_nao_string_levanta_type_error_para_lista():
    with pytest.raises(TypeError):
        strlen(['a', 'b'])


def test_r1_entrada_bytes_conta_bytes():
    # Bytes são sequências; len() conta bytes, comportamento atual fixado
    assert strlen(b'abc') == 3
