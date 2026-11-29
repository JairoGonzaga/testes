"""Testes de regressão para flip_case.

Fixam o comportamento atual da função: inverter maiúsculas e minúsculas.
"""
import pytest

from alvo import flip_case


# R1 — Inverte minúsculas para maiúsculas e maiúsculas para minúsculas

def test_r1_exemplo_da_docstring():
    assert flip_case('Hello') == 'hELLO'


def test_r1_somente_minusculas_vira_maiusculas():
    assert flip_case('hello') == 'HELLO'


def test_r1_somente_maiusculas_vira_minusculas():
    assert flip_case('HELLO') == 'hello'


def test_r1_misto_alternado():
    assert flip_case('aBcDeF') == 'AbCdEf'


def test_r1_string_vazia_retorna_vazia():
    assert flip_case('') == ''


def test_r1_um_caractere_minusculo():
    assert flip_case('a') == 'A'


def test_r1_um_caractere_maiusculo():
    assert flip_case('A') == 'a'


def test_r1_caracteres_sem_caixa_nao_mudam():
    assert flip_case('123 !@#') == '123 !@#'


def test_r1_espacos_nao_mudam():
    assert flip_case('a b C') == 'A B c'


def test_r1_digitos_misturados_com_letras():
    assert flip_case('a1B2c3') == 'A1b2C3'


def test_r1_pontuacao_preservada():
    assert flip_case('Hi, World!') == 'hI, wORLD!'


def test_r1_quebras_de_linha_e_tabs_preservados():
    assert flip_case('Ab\nCd\tEf') == 'aB\ncD\teF'


def test_r1_letras_acentuadas_maiusculas_e_minusculas():
    assert flip_case('ÀéÎõÇ') == 'àÉîÕç'


def test_r1_letra_eszett_alemã():
    # swapcase de 'ß' não altera (não tem forma maiúscula simples no swapcase)
    assert flip_case('straße') == 'STRAßE'


def test_r1_string_longa_repetida():
    entrada = 'AbC' * 1000
    esperado = 'aBc' * 1000
    assert flip_case(entrada) == esperado


def test_r1_inverter_duas_vezes_restaura_original_para_ascii():
    original = 'Hello World 123'
    assert flip_case(flip_case(original)) == original


def test_r1_nao_modifica_string_original():
    original = 'Hello'
    flip_case(original)
    assert original == 'Hello'


@pytest.mark.parametrize(
    'entrada, esperado',
    [
        ('abc', 'ABC'),
        ('ABC', 'abc'),
        ('aBc', 'AbC'),
        ('', ''),
        (' ', ' '),
        ('0', '0'),
    ],
)
def test_r1_parametrizado_valores_limite(entrada, esperado):
    assert flip_case(entrada) == esperado


def test_r1_entrada_nao_string_levanta_attribute_error():
    # Entradas inválidas: o código chama .swapcase(), então não-strings falham
    with pytest.raises(AttributeError):
        flip_case(None)


def test_r1_entrada_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        flip_case(123)


def test_r1_entrada_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        flip_case(['a', 'B'])
