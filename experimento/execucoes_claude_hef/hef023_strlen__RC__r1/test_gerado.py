import pytest

from alvo import strlen


# R1 — Retorna o comprimento da string fornecida


def test_r1_string_vazia_retorna_zero():
    assert strlen('') == 0


def test_r1_string_abc_retorna_tres():
    assert strlen('abc') == 3


def test_r1_string_com_um_caractere_retorna_um():
    assert strlen('a') == 1


def test_r1_string_com_espacos_conta_espacos():
    assert strlen('   ') == 3
    assert strlen('a b c') == 5


def test_r1_string_com_quebra_de_linha_conta_caractere():
    assert strlen('ab\ncd') == 5
    assert strlen('\n') == 1


def test_r1_string_com_tabulacao_conta_caractere():
    assert strlen('a\tb') == 3


def test_r1_string_longa_retorna_comprimento_exato():
    texto = 'x' * 1000
    assert strlen(texto) == 1000


def test_r1_string_com_acentos_conta_caracteres_unicode():
    assert strlen('ção') == 3
    assert strlen('açaí') == 4


def test_r1_string_com_emoji_conta_codepoints():
    assert strlen('😀') == 1
    assert strlen('ab😀') == 3


def test_r1_string_com_caracteres_de_controle_nulos():
    assert strlen('\x00') == 1
    assert strlen('a\x00b') == 3


def test_r1_retorno_e_inteiro():
    resultado = strlen('abc')
    assert isinstance(resultado, int)
    assert not isinstance(resultado, bool)


def test_r1_string_de_um_caractere_multiplicado():
    for n in range(0, 50):
        assert strlen('a' * n) == n


def test_r1_string_com_simbolos_especiais():
    assert strlen('!@#$%^&*()') == 10


def test_r1_string_com_aspas_e_barras():
    assert strlen("'\"\\/") == 4


# Entradas inválidas: o código atual delega a len(), então
# tipos não-str levantam TypeError (comportamento preservado).

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        strlen(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        strlen(123)


def test_r1_entrada_lista_retorna_comprimento_da_lista():
    # len() aceita qualquer sequência; o comportamento atual é preservado.
    assert strlen([1, 2, 3]) == 3
    assert strlen([]) == 0


def test_r1_entrada_tupla_retorna_comprimento_da_tupla():
    assert strlen((1, 2)) == 2


def test_r1_entrada_dict_retorna_numero_de_chaves():
    assert strlen({'a': 1, 'b': 2}) == 2


def test_r1_entrada_float_levanta_type_error():
    with pytest.raises(TypeError):
        strlen(3.5)


def test_r1_entrada_bytes_retorna_numero_de_bytes():
    assert strlen(b'abc') == 3
