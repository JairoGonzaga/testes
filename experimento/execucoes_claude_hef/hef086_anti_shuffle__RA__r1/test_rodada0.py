import pytest
from alvo import anti_shuffle


# R1 — Ordenação dos caracteres de cada palavra por valor ASCII,
# mantendo a ordem das palavras e os espaços.


def test_r1_palavra_unica_ja_ordenada():
    assert anti_shuffle('Hi') == 'Hi'


def test_r1_palavra_unica_desordenada():
    assert anti_shuffle('hello') == 'ehllo'


def test_r1_frase_com_pontuacao_exemplo_da_docstring():
    assert anti_shuffle('Hello World!!!') == 'Hello !!!Wdlor'


def test_r1_ordem_ascii_maiusculas_antes_de_minusculas():
    # 'B' (66) < 'a' (97), então maiúsculas vêm antes de minúsculas
    assert anti_shuffle('aB') == 'Ba'


def test_r1_ordem_ascii_digitos_antes_de_letras():
    # '0' (48) < 'A' (65) < 'a' (97)
    assert anti_shuffle('a0A') == '0Aa'


def test_r1_ordem_ascii_simbolos_antes_de_digitos():
    # '!' (33) < '0' (48)
    assert anti_shuffle('0!') == '!0'


def test_r1_caracteres_repetidos_sao_mantidos():
    assert anti_shuffle('bbaa') == 'aabb'


# Caminho: entrada vazia (split(' ') devolve [''])


def test_r1_string_vazia_retorna_vazia():
    assert anti_shuffle('') == ''


# Caminho: espaços como separadores e preservação de espaços


def test_r1_espacos_preservados_entre_palavras():
    assert anti_shuffle('hi  there') == 'hi  eehrt'


def test_r1_espaco_simples_no_inicio_preservado():
    assert anti_shuffle(' ab') == ' ab'


def test_r1_espaco_simples_no_fim_preservado():
    assert anti_shuffle('ba ') == 'ab '


def test_r1_somente_espacos_preservados():
    assert anti_shuffle('   ') == '   '


def test_r1_multiplas_palavras_mantem_ordem_das_palavras():
    assert anti_shuffle('cba fed') == 'abc def'


# Caminho: tabulação e quebra de linha NÃO são separadores (só ' ' é)


def test_r1_tabulacao_nao_e_separador_e_e_ordenada_junto_da_palavra():
    # '\t' (9) < 'a' (97): fica no início do bloco
    assert anti_shuffle('b\ta') == '\tab'


def test_r1_quebra_de_linha_nao_e_separador():
    # '\n' (10) < 'a' (97)
    assert anti_shuffle('b\na') == '\nab'


# Caminho: unicode / caracteres não ASCII (ordenação por code point)


def test_r1_acentos_ordenados_por_codepoint():
    # 'é' (233) > 'z' (122)
    assert anti_shuffle('éz') == 'zé'


def test_r1_caractere_unicode_unico_inalterado():
    assert anti_shuffle('ç') == 'ç'


# Valores-limite do código: comparação de ordem ASCII nos extremos


def test_r1_menor_codepoint_ascii_nulo_ao_inicio():
    assert anti_shuffle('a\x00') == '\x00a'


def test_r1_palavra_com_um_unico_caractere_inalterada():
    assert anti_shuffle('z') == 'z'


# Entradas inválidas: o código não as trata explicitamente


def test_r1_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        anti_shuffle(None)


def test_r1_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        anti_shuffle(123)


def test_r1_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        anti_shuffle(['ab', 'cd'])
