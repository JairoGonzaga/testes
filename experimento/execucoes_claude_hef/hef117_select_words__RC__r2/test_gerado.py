import pytest
from alvo import select_words


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_exemplo_little_com_4_consoantes():
    assert select_words("Mary had a little lamb", 4) == ["little"]


def test_r1_exemplo_mary_e_lamb_com_3_consoantes():
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]


def test_r1_exemplo_sem_correspondencia_retorna_lista_vazia():
    assert select_words("simple white space", 2) == []


def test_r1_exemplo_world_com_4_consoantes():
    assert select_words("Hello world", 4) == ["world"]


def test_r1_exemplo_uncle_com_3_consoantes():
    assert select_words("Uncle sam", 3) == ["Uncle"]


# ---------------------------------------------------------------------------
# R1 - Entrada vazia: deve retornar lista vazia
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_lista_vazia():
    assert select_words("", 0) == []


def test_r1_string_vazia_com_n_positivo_retorna_lista_vazia():
    assert select_words("", 3) == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert select_words("   ", 1) == []


# ---------------------------------------------------------------------------
# R1 - Caminho do laço externo: split() e ordem de aparecimento
# ---------------------------------------------------------------------------

def test_r1_palavra_unica_que_satisfaz():
    assert select_words("world", 4) == ["world"]


def test_r1_palavra_unica_que_nao_satisfaz():
    assert select_words("world", 3) == []


def test_r1_preserva_ordem_de_aparecimento():
    assert select_words("lamb Mary little", 3) == ["lamb", "Mary"]


def test_r1_multiplos_espacos_entre_palavras_sao_ignorados():
    assert select_words("Mary     had   a  little    lamb", 3) == ["Mary", "lamb"]


def test_r1_espacos_no_inicio_e_fim_sao_ignorados():
    assert select_words("   Mary had a little lamb   ", 3) == ["Mary", "lamb"]


# ---------------------------------------------------------------------------
# R1 - Caminho do if n_consonants == n (valores-limite de n)
# ---------------------------------------------------------------------------

def test_r1_n_zero_seleciona_palavras_so_com_vogais():
    assert select_words("a e i o u", 0) == ["a", "e", "i", "o", "u"]


def test_r1_n_zero_nao_seleciona_palavras_com_consoante():
    assert select_words("a bb e", 0) == ["a", "e"]


def test_r1_n_maior_que_tamanho_da_palavra_nao_seleciona():
    assert select_words("abc", 10) == []


def test_r1_n_igual_ao_tamanho_da_palavra_com_todas_consoantes():
    assert select_words("bcd", 3) == ["bcd"]


def test_r1_n_um_a_menos_de_consoantes_nao_seleciona():
    assert select_words("bcd", 2) == []


def test_r1_n_um_a_mais_de_consoantes_nao_seleciona():
    assert select_words("bcd", 4) == []


def test_r1_n_negativo_nunca_seleciona():
    assert select_words("Mary had a little lamb", -1) == []


# ---------------------------------------------------------------------------
# R1 - Caminho do contador: if word[i].lower() not in vogais
# ---------------------------------------------------------------------------

def test_r1_vogais_minusculas_nao_contam_como_consoantes():
    assert select_words("aeiou", 0) == ["aeiou"]


def test_r1_vogais_maiusculas_nao_contam_como_consoantes():
    assert select_words("AEIOU", 0) == ["AEIOU"]


def test_r1_vogais_mistas_maiusculas_e_minusculas_nao_contam():
    assert select_words("AeIoU", 0) == ["AeIoU"]


def test_r1_consoantes_maiusculas_sao_contadas():
    assert select_words("BCD", 3) == ["BCD"]


def test_r1_consoantes_minusculas_sao_contadas():
    assert select_words("bcd", 3) == ["bcd"]


def test_r1_y_e_tratado_como_consoante():
    # 'y' não está na lista de vogais, portanto é contado como consoante
    assert select_words("yy", 2) == ["yy"]




def test_r1_palavra_com_todas_vogais_nao_seleciona_para_n_positivo():
    assert select_words("aeiou", 1) == []


# ---------------------------------------------------------------------------
# R1 - Comportamento com entrada contendo apenas letras e espaços (premissa)
# ---------------------------------------------------------------------------

def test_r1_palavras_com_mesmo_numero_de_consoantes_todas_retornadas():
    assert select_words("ab ba ca", 1) == ["ab", "ba", "ca"]


def test_r1_nenhuma_palavra_satisfaz_retorna_lista_vazia():
    assert select_words("aaa eee iii", 2) == []


def test_r1_retorna_lista_nova_e_nao_altera_entrada():
    entrada = "Mary had a little lamb"
    resultado = select_words(entrada, 3)
    assert resultado == ["Mary", "lamb"]
    assert entrada == "Mary had a little lamb"


def test_r1_retorno_e_sempre_lista():
    assert isinstance(select_words("Mary had a little lamb", 3), list)
    assert isinstance(select_words("", 3), list)


def test_r1_palavras_retornadas_sao_substrings_originais_com_capitalizacao():
    assert select_words("Uncle sam", 3) == ["Uncle"]
    assert select_words("Uncle sam", 2) == ["sam"]
