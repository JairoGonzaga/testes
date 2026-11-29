import pytest

from alvo import strlen


# R1 — Retorna o comprimento da string fornecida


def test_r1_string_vazia_retorna_zero():
    assert strlen('') == 0


def test_r1_string_abc_retorna_tres():
    assert strlen('abc') == 3


def test_r1_string_de_um_caractere_retorna_um():
    assert strlen('a') == 1


def test_r1_string_com_espacos_conta_espacos():
    assert strlen('   ') == 3
    assert strlen('a b c') == 5


def test_r1_string_com_quebra_de_linha_conta_caractere():
    assert strlen('ab\ncd') == 5


def test_r1_string_com_tabulacao_conta_caractere():
    assert strlen('a\tb') == 3


def test_r1_string_longa_retorna_comprimento_exato():
    texto = 'x' * 1000
    assert strlen(texto) == 1000


def test_r1_string_com_caracteres_unicode_conta_codepoints():
    assert strlen('héllo') == 5
    assert strlen('日本語') == 3


def test_r1_string_com_emoji_conta_codepoint():
    assert strlen('😀') == 1


def test_r1_string_com_caracteres_nulos_conta_todos():
    assert strlen('\x00') == 1
    assert strlen('a\x00b') == 3


def test_r1_retorno_e_inteiro():
    resultado = strlen('abc')
    assert isinstance(resultado, int)
    assert not isinstance(resultado, bool)


def test_r1_retorno_para_string_vazia_e_inteiro():
    assert isinstance(strlen(''), int)


# Entradas inválidas: a função delega a len(), então tipos não-str
# devem gerar TypeError (comportamento atual fixado).


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        strlen(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        strlen(123)


def test_r1_entrada_float_levanta_type_error():
    with pytest.raises(TypeError):
        strlen(1.5)


def test_r1_entrada_lista_retorna_quantidade_de_elementos():
    # len() aceita qualquer sequência; comportamento atual é retornar o número de itens.
    assert strlen([1, 2, 3]) == 3


def test_r1_entrada_lista_vazia_retorna_zero():
    assert strlen([]) == 0


def test_r1_entrada_tupla_retorna_quantidade_de_elementos():
    assert strlen(('a', 'b')) == 2


def test_r1_entrada_bytes_retorna_quantidade_de_bytes():
    assert strlen(b'abc') == 3


def test_r1_entrada_dict_retorna_quantidade_de_chaves():
    assert strlen({'a': 1, 'b': 2}) == 2
