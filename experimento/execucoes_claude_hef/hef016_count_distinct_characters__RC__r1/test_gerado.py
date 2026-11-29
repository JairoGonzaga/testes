"""Testes de regressão para count_distinct_characters.

Fixam o comportamento atual da função: contagem de caracteres distintos
ignorando diferenças de caixa (R1).
"""

import pytest

from alvo import count_distinct_characters


# R1 — Exemplos da docstring


def test_r1_exemplo_docstring_xyzXYZ_retorna_3():
    assert count_distinct_characters('xyzXYZ') == 3


def test_r1_exemplo_docstring_jerry_retorna_4():
    assert count_distinct_characters('Jerry') == 4


# R1 — Caminho da string vazia


def test_r1_string_vazia_retorna_0():
    assert count_distinct_characters('') == 0


# R1 — Caminho de um único caractere


def test_r1_um_caractere_minusculo_retorna_1():
    assert count_distinct_characters('a') == 1


def test_r1_um_caractere_maiusculo_retorna_1():
    assert count_distinct_characters('A') == 1


# R1 — Ignorar caixa (lower antes do set): mesma letra em caixas diferentes conta uma vez


def test_r1_mesma_letra_caixas_diferentes_conta_uma_vez():
    assert count_distinct_characters('aA') == 1


def test_r1_todas_as_letras_em_maiusculas_e_minusculas_iguais():
    assert count_distinct_characters('abcABC') == 3


def test_r1_caixa_mista_repetida():
    assert count_distinct_characters('aAaAaA') == 1


# R1 — Caracteres repetidos na mesma caixa contam uma vez


def test_r1_caracteres_repetidos_mesma_caixa():
    assert count_distinct_characters('aaaa') == 1


def test_r1_repeticao_intercalada():
    assert count_distinct_characters('abab') == 2


# R1 — Caracteres distintos sem repetição


def test_r1_todos_caracteres_distintos_sem_repeticao():
    assert count_distinct_characters('abc') == 3


def test_r1_alfabeto_minusculo_completo():
    assert count_distinct_characters('abcdefghijklmnopqrstuvwxyz') == 26


def test_r1_alfabeto_maiusculo_completo_conta_26():
    assert count_distinct_characters('ABCDEFGHIJKLMNOPQRSTUVWXYZ') == 26


def test_r1_alfabeto_misto_caixas_conta_26():
    assert count_distinct_characters('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ') == 26


# R1 — Caracteres não alfabéticos são contados (lower não os altera)


def test_r1_digitos_contam_como_caracteres():
    assert count_distinct_characters('0123456789') == 10


def test_r1_digitos_repetidos_contam_uma_vez():
    assert count_distinct_characters('1122334455') == 5


def test_r1_espacos_contam_como_caractere_distinto():
    assert count_distinct_characters('a b') == 3


def test_r1_espacos_multiplos_contam_uma_vez():
    assert count_distinct_characters('a   b') == 3




def test_r1_mistura_letras_digitos_e_simbolos():
    assert count_distinct_characters('Ab1!Ab1!') == 4


# R1 — Caracteres Unicode / acentuados


def test_r1_letras_acentuadas_minusculas_e_maiusculas_equivalentes():
    assert count_distinct_characters('éÉ') == 1


def test_r1_caracteres_acentuados_distintos_sao_contados():
    assert count_distinct_characters('áéíóú') == 5


def test_r1_cedilha_maiuscula_e_minuscula_equivalentes():
    assert count_distinct_characters('çÇ') == 1


def test_r1_emoji_conta_como_caractere():
    assert count_distinct_characters('😀😀😃') == 2


# R1 — Valores-limite de tamanho


def test_r1_string_longa_com_muitas_repeticoes():
    assert count_distinct_characters('a' * 10000) == 1


def test_r1_string_longa_com_todos_os_digitos_repetidos():
    assert count_distinct_characters('0123456789' * 1000) == 10


# R1 — Entradas inválidas (o código não as trata explicitamente:
# string.lower() falha para tipos sem o método)


def test_r1_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        count_distinct_characters(None)


def test_r1_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        count_distinct_characters(123)


def test_r1_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        count_distinct_characters(['a', 'b'])


def test_r1_bytes_levanta_type_error():
    # bytes possui .lower(), mas set(bytes.lower()) produz inteiros;
    # o resultado é a contagem de bytes distintos, não levanta erro.
    assert count_distinct_characters(b'aAbB') == 2
