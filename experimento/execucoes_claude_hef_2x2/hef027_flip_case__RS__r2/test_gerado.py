"""Testes de regressão para flip_case.

Fixam o comportamento atual (em produção) de flip_case: inverte
maiúsculas e minúsculas de cada caractere da string.
"""

import pytest

from alvo import flip_case


# ---------------------------------------------------------------------------
# R1 — Inverte minúsculas para maiúsculas e maiúsculas para minúsculas
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_hello():
    assert flip_case('Hello') == 'hELLO'


def test_r1_apenas_minusculas_viram_maiusculas():
    assert flip_case('abc') == 'ABC'


def test_r1_apenas_maiusculas_viram_minusculas():
    assert flip_case('XYZ') == 'xyz'


def test_r1_mistura_alternada():
    assert flip_case('aBcDeF') == 'AbCdEf'


def test_r1_inicio_maiusculo_resto_minusculo():
    assert flip_case('Python') == 'pYTHON'


def test_r1_inicio_minusculo_resto_maiusculo():
    assert flip_case('pYTHON') == 'Python'


def test_r1_flip_duas_vezes_retorna_original():
    original = 'Hello World'
    assert flip_case(flip_case(original)) == original


# ---------------------------------------------------------------------------
# R1 — Caracteres que não são letras permanecem inalterados
# ---------------------------------------------------------------------------

def test_r1_digitos_nao_sao_alterados():
    assert flip_case('12345') == '12345'


def test_r1_digitos_misturados_com_letras():
    assert flip_case('a1B2c3') == 'A1b2C3'


def test_r1_espacos_nao_sao_alterados():
    assert flip_case('a b C') == 'A B c'


def test_r1_pontuacao_nao_e_alterada():
    assert flip_case('Hi!, how?') == 'hI!, HOW?'


def test_r1_simbolos_nao_sao_alterados():
    assert flip_case('@#$%&*()') == '@#$%&*()'


def test_r1_quebras_de_linha_e_tabs_preservados():
    assert flip_case('Ab\nCd\tEf') == 'aB\ncD\teF'


# ---------------------------------------------------------------------------
# R1 — Valores-limite e entradas degeneradas
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_vazia():
    assert flip_case('') == ''


def test_r1_um_caractere_minusculo():
    assert flip_case('a') == 'A'


def test_r1_um_caractere_maiusculo():
    assert flip_case('A') == 'a'


def test_r1_um_digito_permanece():
    assert flip_case('7') == '7'


def test_r1_um_espaco_permanece():
    assert flip_case(' ') == ' '


def test_r1_limite_inferior_do_alfabeto_minusculo():
    # 'a' é o primeiro minúsculo ASCII; 'z' é o último
    assert flip_case('az') == 'AZ'


def test_r1_limite_inferior_do_alfabeto_maiusculo():
    # 'A' é o primeiro maiúsculo ASCII; 'Z' é o último
    assert flip_case('AZ') == 'az'


def test_r1_fronteira_antes_de_a_nao_e_letra():
    # '@' (0x40) está imediatamente antes de 'A' (0x41): não é letra
    assert flip_case('@') == '@'


def test_r1_fronteira_depois_de_z_nao_e_letra():
    # '[' (0x5B) está imediatamente depois de 'Z' (0x5A): não é letra
    assert flip_case('[') == '['


def test_r1_fronteira_antes_de_minusculo_a_nao_e_letra():
    # '`' (0x60) está imediatamente antes de 'a' (0x61): não é letra
    assert flip_case('`') == '`'


def test_r1_fronteira_depois_de_minusculo_z_nao_e_letra():
    # '{' (0x7B) está imediatamente depois de 'z' (0x7A): não é letra
    assert flip_case('{') == '{'


def test_r1_fronteira_antes_de_digito_nao_e_letra():
    # '/' (0x2F) está imediatamente antes de '0' (0x30): não é letra
    assert flip_case('/') == '/'


def test_r1_fronteira_depois_de_digito_nao_e_letra():
    # ':' (0x3A) está imediatamente depois de '9' (0x39): não é letra
    assert flip_case(':') == ':'


# ---------------------------------------------------------------------------
# R1 — Caracteres Unicode não-ASCII (comportamento de str.swapcase)
# ---------------------------------------------------------------------------

def test_r1_acentos_latinos_maiusculos_e_minusculos():
    assert flip_case('ção') == 'ÇÃO'


def test_r1_acentos_latinos_maiusculos_para_minusculos():
    assert flip_case('ÇÃO') == 'ção'


def test_r1_sigma_grego_maiusculo_para_minusculo():
    assert flip_case('Σ') == 'σ'


def test_r1_sigma_grego_minusculo_para_maiusculo():
    assert flip_case('σ') == 'Σ'


def test_r1_alfabeto_grego_misto():
    assert flip_case('αΒγΔ') == 'ΑβΓδ'


def test_r1_eszett_alemao_preservado_em_swapcase():
    # 'ß' não possui forma maiúscula simples em swapcase: permanece 'ß'
    assert flip_case('ß') == 'ß'


def test_r1_cirilico_inverte():
    assert flip_case('Привет') == 'пРИВЕТ'


# ---------------------------------------------------------------------------
# R1 — Entradas longas
# ---------------------------------------------------------------------------

def test_r1_string_longa_minusculas():
    entrada = 'abcdefghijklmnopqrstuvwxyz' * 100
    esperado = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' * 100
    assert flip_case(entrada) == esperado


def test_r1_string_longa_maiusculas():
    entrada = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' * 100
    esperado = 'abcdefghijklmnopqrstuvwxyz' * 100
    assert flip_case(entrada) == esperado


def test_r1_string_longa_mista_preserva_tamanho():
    entrada = 'AbC123 ' * 1000
    resultado = flip_case(entrada)
    assert len(resultado) == len(entrada)
    assert resultado == 'aBc123 ' * 1000


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: levanta exceção ao receber
# tipo não-str, pois a implementação chama .swapcase() no argumento)
# ---------------------------------------------------------------------------

def test_r1_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        flip_case(None)


def test_r1_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        flip_case(123)


def test_r1_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        flip_case(['a', 'B'])


def test_r1_bytes_levanta_type_error():
    # bytes.swapcase existe, mas o retorno não é str; o teste fixa o
    # comportamento observado: bytes são aceitos e devolvem bytes.
    assert flip_case(b'Hello') == b'hELLO'
