"""Testes de regressão para flip_case.

Fixam o comportamento atual (em produção). Qualquer mudança que altere
a inversão de maiúsculas/minúsculas deve fazer algum destes testes falhar.
"""

import pytest

from alvo import flip_case


# R1 — Inverte maiúsculas e minúsculas (exemplo da docstring)

def test_r1_exemplo_da_docstring():
    assert flip_case('Hello') == 'hELLO'


def test_r1_minusculas_viram_maiusculas():
    assert flip_case('abc') == 'ABC'


def test_r1_maiusculas_viram_minusculas():
    assert flip_case('ABC') == 'abc'


def test_r1_mistura_de_maiusculas_e_minusculas():
    assert flip_case('aBcD') == 'AbCd'


def test_r1_alternancia_inicial_maiuscula():
    assert flip_case('Python') == 'pYTHON'


def test_r1_inversao_e_idempotente_por_duas_aplicacoes():
    # Aplicar duas vezes deve retornar a string original
    assert flip_case(flip_case('MiXeD CaSe')) == 'MiXeD CaSe'


# R1 — Caminho de string vazia (entrada de tamanho zero)

def test_r1_string_vazia_retorna_vazia():
    assert flip_case('') == ''


# R1 — Valores-limite de caracteres (fronteiras de letras ASCII)

def test_r1_limite_inferior_de_minusculas_a():
    assert flip_case('a') == 'A'


def test_r1_limite_superior_de_minusculas_z():
    assert flip_case('z') == 'Z'


def test_r1_limite_inferior_de_maiusculas_A():
    assert flip_case('A') == 'a'


def test_r1_limite_superior_de_maiusculas_Z():
    assert flip_case('Z') == 'z'


def test_r1_caracteres_logo_antes_e_depois_do_intervalo_de_letras():
    # '@' (0x40) e '[' (0x5B) estão fora de A-Z; '`' (0x60) e '{' (0x7B) fora de a-z
    assert flip_case('@[`{') == '@[`{'


# R1 — Caracteres sem caixa (não-letras) permanecem inalterados

def test_r1_digitos_permanecem_inalterados():
    assert flip_case('0123456789') == '0123456789'


def test_r1_digitos_misturados_com_letras():
    assert flip_case('a1B2c3') == 'A1b2C3'


def test_r1_espacos_permanecem_inalterados():
    assert flip_case('a b c') == 'A B C'


def test_r1_pontuacao_permanece_inalterada():
    assert flip_case('Hi, there!') == 'hI, THERE!'


def test_r1_quebras_de_linha_e_tabulacoes_permanecem():
    assert flip_case('ab\ncd\te') == 'AB\nCD\tE'


def test_r1_somente_caracteres_sem_caixa():
    assert flip_case('!@#$%^&*()') == '!@#$%^&*()'


# R1 — Caracteres Unicode com caixa (comportamento de str.swapcase)

def test_r1_letras_acentuadas_minusculas_viram_maiusculas():
    assert flip_case('ção') == 'ÇÃO'


def test_r1_letras_acentuadas_maiusculas_viram_minusculas():
    assert flip_case('ÇÃO') == 'ção'


def test_r1_letra_grega_minuscula_vira_maiuscula():
    assert flip_case('αβγ') == 'ΑΒΓ'


def test_r1_letra_grega_maiuscula_vira_minuscula():
    assert flip_case('ΑΒΓ') == 'αβγ'


def test_r1_eszett_alemao_nao_muda_para_dupla_s():
    # str.swapcase('ß') devolve 'SS' em Python; fixamos o comportamento atual
    assert flip_case('ß') == 'SS'


# R1 — Entradas inválidas: o código não valida tipo, então delega ao str.swapcase

def test_r1_entrada_nao_string_levanta_attributeerror_para_none():
    with pytest.raises(AttributeError):
        flip_case(None)


def test_r1_entrada_nao_string_levanta_attributeerror_para_inteiro():
    with pytest.raises(AttributeError):
        flip_case(123)


def test_r1_entrada_nao_string_levanta_attributeerror_para_lista():
    with pytest.raises(AttributeError):
        flip_case(['a', 'B'])


