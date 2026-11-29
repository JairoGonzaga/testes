"""Testes de regressão para flip_case.

Fixam o comportamento atual de produção: inverte maiúsculas e minúsculas.
"""
import pytest

from alvo import flip_case


# R1 — Inverte minúsculas para maiúsculas e maiúsculas para minúsculas

def test_r1_exemplo_da_docstring_hello():
    assert flip_case('Hello') == 'hELLO'


def test_r1_somente_minusculas_viram_maiusculas():
    assert flip_case('hello') == 'HELLO'


def test_r1_somente_maiusculas_viram_minusculas():
    assert flip_case('HELLO') == 'hello'


def test_r1_misto_alternado():
    assert flip_case('aBcD') == 'AbCd'


def test_r1_string_vazia_retorna_vazia():
    assert flip_case('') == ''


def test_r1_um_caractere_minusculo():
    assert flip_case('a') == 'A'


def test_r1_um_caractere_maiusculo():
    assert flip_case('A') == 'a'


def test_r1_caracteres_nao_alfabeticos_permanecem_iguais():
    assert flip_case('123 !@#') == '123 !@#'


def test_r1_mistura_letras_e_nao_letras():
    assert flip_case('Ab1 Cd!') == 'aB1 cD!'


def test_r1_espacos_preservados():
    assert flip_case('a b C') == 'A B c'


def test_r1_quebras_de_linha_e_tabs_preservados():
    assert flip_case('Ab\nCd\tEf') == 'aB\ncD\teF'


def test_r1_string_nao_alterada_em_comprimento():
    entrada = 'Python Testing 3.12'
    assert len(flip_case(entrada)) == len(entrada)


def test_r1_inversao_dupla_restaura_original():
    entrada = 'Hello World'
    assert flip_case(flip_case(entrada)) == entrada


def test_r1_letras_acentuadas_maiusculas_e_minusculas():
    assert flip_case('Ção') == 'çÃO'


def test_r1_letras_acentuadas_minusculas_viram_maiusculas():
    assert flip_case('ãé') == 'ÃÉ'


def test_r1_letras_acentuadas_maiusculas_viram_minusculas():
    assert flip_case('ÃÉ') == 'ãé'


def test_r1_caractere_sem_caixa_permanece_inalterado():
    # Dígitos e símbolos não possuem caixa
    assert flip_case('1') == '1'
    assert flip_case('_') == '_'


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ('', ''),
        ('a', 'A'),
        ('A', 'a'),
        ('Hello', 'hELLO'),
        ('hELLO', 'Hello'),
        ('123', '123'),
        ('a1B2', 'A1b2'),
    ],
)
def test_r1_parametrizado_casos_de_fronteira(entrada, esperado):
    assert flip_case(entrada) == esperado


# Entradas inválidas (comportamento atual: não-string levanta AttributeError
# por delegar a str.swapcase)

def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        flip_case(None)


def test_r1_entrada_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        flip_case(123)


def test_r1_entrada_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        flip_case(['a', 'B'])
