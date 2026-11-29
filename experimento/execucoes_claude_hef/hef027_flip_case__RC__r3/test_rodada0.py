"""Testes de regressão para flip_case.

Fixam o comportamento atual (correto e em produção): inverte maiúsculas e
minúsculas de cada caractere da string.
"""

import pytest

from alvo import flip_case


# R1 — Inversão de caixa conforme a docstring


def test_r1_exemplo_da_docstring():
    assert flip_case('Hello') == 'hELLO'


def test_r1_apenas_minusculas_viram_maiusculas():
    assert flip_case('hello') == 'HELLO'


def test_r1_apenas_maiusculas_viram_minusculas():
    assert flip_case('HELLO') == 'hello'


def test_r1_mistura_de_caixas_alternadas():
    assert flip_case('aBcDeF') == 'AbCdEf'


def test_r1_inverte_a_caixa_de_cada_caractere_individualmente():
    assert flip_case('Pp') == 'pP'


# R1 — Valores-limite


def test_r1_string_vazia_retorna_vazia():
    assert flip_case('') == ''


def test_r1_um_unico_caractere_minusculo():
    assert flip_case('a') == 'A'


def test_r1_um_unico_caractere_maiusculo():
    assert flip_case('A') == 'a'


def test_r1_limite_inferior_do_alfabeto_minusculo():
    assert flip_case('a') == 'A'
    assert flip_case('z') == 'Z'


def test_r1_limite_superior_do_alfabeto_maiusculo():
    assert flip_case('A') == 'a'
    assert flip_case('Z') == 'z'


# R1 — Caracteres sem caixa permanecem inalterados


def test_r1_digitos_permanecem_inalterados():
    assert flip_case('12345') == '12345'


def test_r1_espacos_permanecem_inalterados():
    assert flip_case('a b C') == 'A B c'


def test_r1_pontuacao_permanece_inalterada():
    assert flip_case('Hi!?.,') == 'hI!?.,'


def test_r1_mistura_letras_digitos_e_simbolos():
    assert flip_case('Ab1@Cd2#') == 'aB1@cD2#'


def test_r1_quebras_de_linha_e_tabulacoes_permanecem():
    assert flip_case('Ab\nCd\tEf') == 'aB\ncD\teF'


# R1 — Caracteres Unicode com caixa


def test_r1_letras_acentuadas_minusculas_viram_maiusculas():
    assert flip_case('ção') == 'ÇÃO'


def test_r1_letras_acentuadas_maiusculas_viram_minusculas():
    assert flip_case('ÇÃO') == 'ção'


def test_r1_letra_eszett_alemã_segue_swapcase():
    assert flip_case('straße') == 'STRASSE'


def test_r1_caracteres_gregos():
    assert flip_case('αβγ') == 'ΑΒΓ'
    assert flip_case('ΑΒΓ') == 'αβγ'


# R1 — Idempotência por par (inverter duas vezes restaura a original)
# Observação: o comportamento é fixado como está; não se afirma aqui a
# identidade para strings com ß, cuja caixa não é simétrica.


@pytest.mark.parametrize('entrada', ['Hello', 'aBcDeF', 'Ab1@Cd2#', 'ção', 'αβγ', ''])
def test_r1_dupla_inversao_restaura_original(entrada):
    assert flip_case(flip_case(entrada)) == entrada


# R1 — Entradas inválidas (o código não as trata: delega ao str.swapcase)


def test_r1_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        flip_case(None)


def test_r1_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        flip_case(123)




def test_r1_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        flip_case(['Hello'])


# R1 — Tipo e identidade do retorno


def test_r1_retorno_e_do_tipo_str():
    assert isinstance(flip_case('Hello'), str)


def test_r1_nao_modifica_a_string_original():
    original = 'Hello'
    flip_case(original)
    assert original == 'Hello'
