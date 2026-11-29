import pytest

from alvo import flip_case


# R1: para uma string dada, letras minúsculas viram maiúsculas e maiúsculas viram minúsculas.

def test_r1_exemplo_da_docstring():
    # Exemplo literal da docstring: 'Hello' -> 'hELLO'
    assert flip_case('Hello') == 'hELLO'


def test_r1_todas_minusculas_viram_maiusculas():
    assert flip_case('abc') == 'ABC'


def test_r1_todas_maiusculas_viram_minusculas():
    assert flip_case('XYZ') == 'xyz'


def test_r1_mistura_alternada():
    assert flip_case('aBcD') == 'AbCd'


def test_r1_string_vazia_retorna_vazia():
    # Fronteira: string vazia não possui caracteres para inverter.
    assert flip_case('') == ''


def test_r1_caractere_unico_minusculo():
    # Fronteira: um único caractere minúsculo.
    assert flip_case('a') == 'A'


def test_r1_caractere_unico_maiusculo():
    # Fronteira: um único caractere maiúsculo.
    assert flip_case('Z') == 'z'


def test_r1_caracteres_sem_caixa_permanecem_inalterados():
    # Dígitos e símbolos não são letras minúsculas nem maiúsculas.
    assert flip_case('123!@#') == '123!@#'


def test_r1_mistura_com_nao_letras_inverte_apenas_letras():
    assert flip_case('a1B2 c3') == 'A1b2 C3'


def test_r1_inversao_dupla_restaura_original():
    # Aplicar a regra duas vezes deve devolver a string original.
    original = 'Hello World'
    assert flip_case(flip_case(original)) == original
