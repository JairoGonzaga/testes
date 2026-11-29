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
    assert strlen('a\nb') == 3


def test_r1_string_longa():
    assert strlen('x' * 1000) == 1000


def test_r1_string_com_caracteres_unicode_conta_codepoints():
    assert strlen('ção') == 4
    assert strlen('日本語') == 3


def test_r1_string_com_emoji_conta_codepoint():
    assert strlen('😀') == 1


def test_r1_retorno_e_inteiro():
    resultado = strlen('abc')
    assert isinstance(resultado, int)


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ('', 0),
        ('a', 1),
        ('abc', 3),
        ('hello world', 11),
        ('\t', 1),
    ],
)
def test_r1_parametrizado_valores_conhecidos(entrada, esperado):
    assert strlen(entrada) == esperado


# Entradas inválidas: o código atual delega a len(), que levanta TypeError
# para tipos que não possuem comprimento.


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        strlen(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        strlen(123)


def test_r1_entrada_float_levanta_type_error():
    with pytest.raises(TypeError):
        strlen(1.5)
