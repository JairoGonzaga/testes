import pytest
from alvo import anti_shuffle


# R1 — Ordenação dos caracteres de cada palavra por valor ASCII,
# mantendo a ordem das palavras e os espaços.


def test_r1_palavra_unica_ja_ordenada_nao_muda():
    assert anti_shuffle('Hi') == 'Hi'


def test_r1_palavra_minuscula_e_ordenada():
    assert anti_shuffle('hello') == 'ehllo'


def test_r1_frase_com_pontuacao_preserva_ordem_das_palavras():
    assert anti_shuffle('Hello World!!!') == 'Hello !!!Wdlor'


def test_r1_string_vazia_retorna_string_vazia():
    assert anti_shuffle('') == ''


def test_r1_apenas_um_caractere():
    assert anti_shuffle('a') == 'a'


def test_r1_palavra_com_caracteres_repetidos():
    assert anti_shuffle('banana') == 'aaabnn'


def test_r1_palavra_ja_em_ordem_crescente_inalterada():
    assert anti_shuffle('abc') == 'abc'


def test_r1_palavra_em_ordem_decrescente_e_invertida_na_ordenacao():
    assert anti_shuffle('cba') == 'abc'


def test_r1_ordenacao_por_ascii_maiusculas_antes_de_minusculas():
    # 'B' (66) < 'a' (97): maiúsculas vêm antes das minúsculas
    assert anti_shuffle('aB') == 'Ba'


def test_r1_ordenacao_por_ascii_digitos_antes_de_letras():
    # '0' (48) < 'A' (65) < 'a' (97)
    assert anti_shuffle('a0A') == '0Aa'


def test_r1_ordenacao_por_ascii_pontuacao_antes_de_digitos():
    # '!' (33) < '0' (48)
    assert anti_shuffle('0!') == '!0'


def test_r1_palavras_com_maiusculas_e_minusculas_misturadas():
    assert anti_shuffle('zZyY') == 'YZyz'


# Limites de separação por espaço (' ') — valores-limite do split.


def test_r1_espaco_simples_separa_palavras_e_preserva_separador():
    assert anti_shuffle('ba dc') == 'ab cd'


def test_r1_multiplos_espacos_consecutivos_sao_preservados():
    # split(' ') gera palavras vazias entre espaços consecutivos
    assert anti_shuffle('ba  dc') == 'ab  cd'


def test_r1_espaco_no_inicio_e_preservado():
    assert anti_shuffle(' ba') == ' ab'


def test_r1_espaco_no_fim_e_preservado():
    assert anti_shuffle('ba ') == 'ab '


def test_r1_somente_espacos_sao_preservados():
    assert anti_shuffle('   ') == '   '


def test_r1_somente_um_espaco_e_preservado():
    assert anti_shuffle(' ') == ' '


def test_r1_tab_nao_e_separador_e_e_ordenado_como_caractere():
    # '\t' (9) é menor que letras; não separa palavras, apenas é ordenado
    assert anti_shuffle('b\ta') == '\tab'


def test_r1_quebra_de_linha_nao_e_separador_e_e_ordenada():
    # '\n' (10) é ordenado como caractere comum dentro da "palavra"
    assert anti_shuffle('b\na') == '\nab'


def test_r1_palavras_vazias_e_espacos_mistos():
    assert anti_shuffle(' a  b ') == ' a  b '


def test_r1_caractere_espaco_nao_e_reordenado_dentro_de_palavra():
    # Espaço sempre separa; nunca entra dentro de uma palavra ordenada
    assert anti_shuffle('cb a') == 'bc a'


# Caracteres não ASCII (comportamento atual: ordenação por code point Unicode)


def test_r1_caracteres_acentuados_ordenados_por_codepoint():
    # 'á' (225) > 'z' (122): ordenação por code point
    assert anti_shuffle('áz') == 'zá'


def test_r1_caracteres_unicode_ordenados_por_codepoint():
    # 'é' (233) > 'ê' (234)? Não: 'é'=233, 'ê'=234 -> 'é' vem antes
    assert anti_shuffle('êé') == 'éê'


# Entradas inválidas (comportamento atual: lançam exceção)


def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        anti_shuffle(None)


def test_r1_entrada_inteira_levanta_attribute_error():
    with pytest.raises(AttributeError):
        anti_shuffle(123)


def test_r1_entrada_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        anti_shuffle(['ba', 'dc'])


def test_r1_entrada_bytes_levanta_type_error():
    # bytes.split(' ') com str separador levanta TypeError
    with pytest.raises(TypeError):
        anti_shuffle(b'ba dc')
