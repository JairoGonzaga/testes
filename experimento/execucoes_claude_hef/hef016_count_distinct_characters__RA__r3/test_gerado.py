import pytest

from alvo import count_distinct_characters


# R1 — Contagem de caracteres distintos, sem diferenciar maiúsculas de minúsculas

def test_r1_exemplo_da_docstring_xyzXYZ():
    assert count_distinct_characters('xyzXYZ') == 3


def test_r1_exemplo_da_docstring_jerry():
    assert count_distinct_characters('Jerry') == 4


def test_r1_string_vazia_retorna_zero():
    assert count_distinct_characters('') == 0


def test_r1_um_unico_caractere_retorna_um():
    assert count_distinct_characters('a') == 1


def test_r1_caractere_repetido_conta_uma_vez():
    assert count_distinct_characters('aaaa') == 1


def test_r1_todos_caracteres_distintos_minusculos():
    assert count_distinct_characters('abc') == 3


def test_r1_maiusculas_e_minusculas_sao_equivalentes():
    assert count_distinct_characters('aA') == 1


def test_r1_somente_maiusculas_iguais_a_minusculas():
    assert count_distinct_characters('ABCabc') == 3


def test_r1_todas_maiusculas_distintas():
    assert count_distinct_characters('ABC') == 3


def test_r1_mistura_de_caso_com_repeticoes():
    assert count_distinct_characters('AaBbCc') == 3


def test_r1_string_com_espacos_conta_espaco_como_caractere():
    # Espaço é caractere distinto; 'a', ' ', 'b' -> 3
    assert count_distinct_characters('a a b') == 3


def test_r1_apenas_espacos_conta_como_um():
    assert count_distinct_characters('   ') == 1


def test_r1_digitos_sao_contados():
    assert count_distinct_characters('0123456789') == 10


def test_r1_digitos_repetidos_contam_uma_vez():
    assert count_distinct_characters('1122334455') == 5


def test_r1_caracteres_especiais_sao_contados():
    assert count_distinct_characters('!@#!@#') == 3


def test_r1_caracteres_unicode_nao_ascii():
    # 'é' e 'É' são equivalentes após lower(); 'ß' permanece distinto
    assert count_distinct_characters('éÉß') == 2


def test_r1_string_longa_com_muitas_repeticoes():
    assert count_distinct_characters('abc' * 1000) == 3


def test_r1_alfabeto_completo_maiusculo_e_minusculo():
    assert count_distinct_characters('abcdefghijklmnopqrstuvwxyz') == 26
    assert count_distinct_characters('ABCDEFGHIJKLMNOPQRSTUVWXYZ') == 26
    assert count_distinct_characters(
        'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    ) == 26


def test_r1_retorno_e_inteiro():
    resultado = count_distinct_characters('Jerry')
    assert isinstance(resultado, int)


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ('xyzXYZ', 3),
        ('Jerry', 4),
        ('', 0),
        ('a', 1),
        ('aA', 1),
        ('aaaa', 1),
    ],
)
def test_r1_parametrizado_casos_representativos(entrada, esperado):
    assert count_distinct_characters(entrada) == esperado


# Entradas inválidas: o código atual não valida tipo; chamadas com não-string
# levantam AttributeError ao chamar .lower().

def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        count_distinct_characters(None)


def test_r1_entrada_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        count_distinct_characters(123)


def test_r1_entrada_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        count_distinct_characters(['a', 'b'])
