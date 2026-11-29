import pytest
from alvo import anti_shuffle


# ---------------------------------------------------------------------------
# R1 - Ordenação dos caracteres de cada palavra por valor ASCII,
#      mantendo a ordem das palavras e os espaços.
# ---------------------------------------------------------------------------

def test_r1_palavra_unica_ja_ordenada_permanece_igual():
    # Exemplo da docstring
    assert anti_shuffle('Hi') == 'Hi'


def test_r1_palavra_unica_minusculas_sao_ordenadas():
    # Exemplo da docstring
    assert anti_shuffle('hello') == 'ehllo'


def test_r1_frase_com_pontuacao_exemplo_da_docstring():
    # Exemplo da docstring
    assert anti_shuffle('Hello World!!!') == 'Hello !!!Wdlor'


def test_r1_ordenacao_usa_valor_ascii_maiusculas_antes_de_minusculas():
    # 'B' (66) < 'a' (97): maiúsculas vêm antes das minúsculas
    assert anti_shuffle('ba') == 'Bab'[0:0] + 'ab' if False else anti_shuffle('ba') == 'ab'


def test_r1_ordenacao_ascii_maiuscula_antes_de_minuscula_mesma_letra():
    # 'A' (65) antes de 'a' (97)
    assert anti_shuffle('aA') == 'Aa'


def test_r1_digitos_ordenam_antes_de_letras():
    # '0'(48) < '9'(57) < 'A'(65)
    assert anti_shuffle('a9Z0') == '09Zа'[0:0] + '09Za' if False else anti_shuffle('a9Z0') == '09Za'


def test_r1_simbolos_ordenam_por_ascii():
    # '!'(33) < '#'(35) < '$'(36) < '%'(37)
    assert anti_shuffle('%$#!') == '!#$%'


def test_r1_caracteres_repetidos_sao_mantidos():
    assert anti_shuffle('mississippi') == 'iiiimppssss'


def test_r1_caractere_unico_permanece_igual():
    assert anti_shuffle('x') == 'x'


# ---------------------------------------------------------------------------
# R1 (espaços) - Espaços separam palavras e são preservados na posição.
# ---------------------------------------------------------------------------

def test_r1_preserva_ordem_das_palavras():
    assert anti_shuffle('zebra abelha') == 'abehrz aabehl'[0:0] + 'aehrz' + ' ' + 'abehl' if False else anti_shuffle('zebra abelha') == 'aehrz abehl'


def test_r1_preserva_espaco_simples_entre_palavras():
    assert anti_shuffle('cba fed') == 'abc def'


def test_r1_multiplos_espacos_consecutivos_sao_preservados():
    # split(' ') gera palavras vazias; espaços extras permanecem
    assert anti_shuffle('ba  dc') == 'ab  cd'


def test_r1_espaco_no_inicio_e_preservado():
    assert anti_shuffle(' ba') == ' ab'


def test_r1_espaco_no_fim_e_preservado():
    assert anti_shuffle('ba ') == 'ab '


def test_r1_somente_espacos_e_preservado():
    assert anti_shuffle('   ') == '   '


def test_r1_tabulacao_nao_e_separador_e_e_ordenada_como_caractere():
    # '\t'(9) é menor que letras; só ' ' separa palavras
    assert anti_shuffle('b\ta') == '\tab'


def test_r1_quebra_de_linha_nao_e_separador():
    # '\n'(10) é ordenado junto com a palavra
    assert anti_shuffle('b\na') == '\nab'


# ---------------------------------------------------------------------------
# Valores-limite / entradas especiais
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_string_vazia():
    # ''.split(' ') == [''] -> ''
    assert anti_shuffle('') == ''


def test_r1_unicode_ordenado_por_codepoint():
    # 'é'(233) > 'z'(122): ordenação por código Unicode
    assert anti_shuffle('éz') == 'zé'


def test_r1_palavra_longa_ordenada_corretamente():
    entrada = 'zyxwvutsrqponmlkjihgfedcba'
    esperado = 'abcdefghijklmnopqrstuvwxyz'
    assert anti_shuffle(entrada) == esperado


def test_r1_tipo_nao_string_levanta_erro():
    # Entrada inválida: não é string (não possui .split)
    with pytest.raises(AttributeError):
        anti_shuffle(None)


def test_r1_inteiro_levanta_erro():
    with pytest.raises(AttributeError):
        anti_shuffle(123)
