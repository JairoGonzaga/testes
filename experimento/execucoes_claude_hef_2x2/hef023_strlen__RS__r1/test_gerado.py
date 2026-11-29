import pytest

from alvo import strlen


# R1 — Retorna o comprimento da string fornecida


def test_r1_string_vazia_retorna_zero():
    assert strlen('') == 0


def test_r1_string_abc_retorna_tres():
    assert strlen('abc') == 3


def test_r1_string_de_um_caractere():
    assert strlen('a') == 1


def test_r1_string_com_espacos_conta_espacos():
    assert strlen('   ') == 3
    assert strlen('a b c') == 5


def test_r1_string_com_quebra_de_linha_e_tab():
    assert strlen('a\nb') == 3
    assert strlen('a\tb') == 3


def test_r1_string_com_acentos_conta_caracteres_unicode():
    assert strlen('ção') == 3
    assert strlen('ã') == 1


def test_r1_string_com_emoji_conta_pontos_de_codigo():
    assert strlen('😀') == 1


def test_r1_string_longa():
    assert strlen('x' * 10000) == 10000


def test_r1_string_com_caracteres_especiais():
    assert strlen('!@#$%^&*()') == 10


def test_r1_comprimento_igual_a_soma_de_concatenacao():
    assert strlen('abc' + 'de') == strlen('abc') + strlen('de')


# Entradas inválidas (o código atual delega a len(), que levanta TypeError
# para tipos sem comprimento)


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        strlen(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        strlen(123)


def test_r1_entrada_float_levanta_type_error():
    with pytest.raises(TypeError):
        strlen(1.5)


def test_r1_entrada_bool_levanta_type_error():
    with pytest.raises(TypeError):
        strlen(True)


# Tipos sequenciais não-string: o código atual aceita por usar len()


def test_r1_lista_retorna_quantidade_de_elementos():
    assert strlen([1, 2, 3]) == 3


def test_r1_lista_vazia_retorna_zero():
    assert strlen([]) == 0


def test_r1_tupla_retorna_quantidade_de_elementos():
    assert strlen((1, 2)) == 2


def test_r1_dicionario_retorna_quantidade_de_chaves():
    assert strlen({'a': 1, 'b': 2}) == 2
