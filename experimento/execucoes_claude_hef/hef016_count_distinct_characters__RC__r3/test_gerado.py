"""Testes de regressão para count_distinct_characters.

Fixam o comportamento atual: contagem de caracteres distintos ignorando caixa.
"""
import pytest

from alvo import count_distinct_characters


# R1 — Exemplos da docstring

def test_r1_docstring_exemplo_xyzXYZ():
    assert count_distinct_characters('xyzXYZ') == 3


def test_r1_docstring_exemplo_jerry():
    assert count_distinct_characters('Jerry') == 4


# R1 — Caminho: string vazia (laço/conjunto vazio)

def test_r1_string_vazia_retorna_zero():
    assert count_distinct_characters('') == 0


# R1 — Caminho: um único caractere

def test_r1_um_caractere_minusculo():
    assert count_distinct_characters('a') == 1


def test_r1_um_caractere_maiusculo_conta_como_um():
    assert count_distinct_characters('A') == 1


# R1 — Caminho: repetição de caractere (conjunto remove duplicatas)

def test_r1_todos_caracteres_iguais():
    assert count_distinct_characters('aaaaaa') == 1


def test_r1_repeticao_em_sequencia_e_intercalada():
    assert count_distinct_characters('abababab') == 2


# R1 — Ignorar caixa (lower): mesmo caractere em caixas diferentes conta uma vez

def test_r1_caixa_diferente_mesmo_caractere_conta_uma_vez():
    assert count_distinct_characters('aA') == 1


def test_r1_caixa_mista_todas_letras_mesma_base():
    assert count_distinct_characters('abcABC') == 3




# R1 — Valores-limite entre letras e não letras

def test_r1_letra_e_mesmo_simbolo_contam_separadamente():
    assert count_distinct_characters('a1') == 2


def test_r1_espacos_contam_como_caracteres_distintos():
    assert count_distinct_characters('a a') == 2


def test_r1_apenas_espacos_repetidos():
    assert count_distinct_characters('   ') == 1


def test_r1_digitos_distintos_e_repetidos():
    assert count_distinct_characters('0123456789') == 10
    assert count_distinct_characters('00112233') == 4


def test_r1_pontuacao_conta_como_caractere():
    assert count_distinct_characters('!?.!?.') == 3


# R1 — Caracteres Unicode / não ASCII (comportamento atual de lower())

def test_r1_acentos_minusculos_e_maiusculos_equivalentes():
    assert count_distinct_characters('ÁáÉé') == 2


def test_r1_cedilha_maiuscula_e_minuscula():
    assert count_distinct_characters('Çç') == 1


def test_r1_caractere_unicode_nao_latino():
    assert count_distinct_characters('ΑαΒβ') == 2


# R1 — Entradas inválidas (o código não as trata: qualquer não-str levanta erro)

def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        count_distinct_characters(None)


def test_r1_entrada_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        count_distinct_characters(123)


def test_r1_entrada_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        count_distinct_characters(['a', 'b'])


# R1 — Tipo de retorno

def test_r1_retorno_e_inteiro():
    resultado = count_distinct_characters('abc')
    assert isinstance(resultado, int)
    assert resultado == 3
