import pytest
from alvo import select_words


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_exemplo_little_com_4_consoantes():
    assert select_words("Mary had a little lamb", 4) == ["little"]


def test_r1_exemplo_mary_e_lamb_com_3_consoantes():
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]


def test_r1_exemplo_sem_palavras_correspondentes():
    assert select_words("simple white space", 2) == []


def test_r1_exemplo_world_com_4_consoantes():
    assert select_words("Hello world", 4) == ["world"]


def test_r1_exemplo_uncle_com_3_consoantes():
    assert select_words("Uncle sam", 3) == ["Uncle"]


# ---------------------------------------------------------------------------
# R1 - Entrada vazia (string vazia retorna lista vazia)
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_lista_vazia():
    assert select_words("", 0) == []


def test_r1_string_vazia_com_n_positivo_retorna_lista_vazia():
    assert select_words("", 3) == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert select_words("     ", 1) == []


# ---------------------------------------------------------------------------
# R1 - Caminho do laço: split() descarta espaços múltiplos e nas bordas
# ---------------------------------------------------------------------------

def test_r1_espacos_multiplos_entre_palavras_sao_ignorados():
    assert select_words("Hello    world", 4) == ["world"]


def test_r1_espacos_nas_bordas_sao_ignorados():
    assert select_words("   Hello world   ", 4) == ["world"]


def test_r1_ordem_das_palavras_e_preservada():
    # Ambas têm 3 consoantes; a ordem de aparição deve ser mantida
    assert select_words("Uncle sam Mary", 3) == ["Uncle", "sam", "Mary"]


# ---------------------------------------------------------------------------
# R1 - Caminho do if (n_consonants == n): contagem exata
# ---------------------------------------------------------------------------

def test_r1_palavra_unica_com_contagem_exata_e_incluida():
    assert select_words("lamb", 3) == ["lamb"]


def test_r1_palavra_unica_com_contagem_diferente_e_excluida():
    assert select_words("lamb", 2) == []


def test_r1_palavra_so_com_vogais_tem_zero_consoantes():
    assert select_words("aeiou", 0) == ["aeiou"]


def test_r1_palavra_so_com_vogais_nao_entra_com_n_positivo():
    assert select_words("aeiou", 1) == []


# ---------------------------------------------------------------------------
# R1 - Caminho do if word[i].lower() not in [...]: vogais e case-insensitive
# ---------------------------------------------------------------------------

def test_r1_vogais_minusculas_nao_contam_como_consoantes():
    assert select_words("aeiou", 0) == ["aeiou"]


def test_r1_vogais_maiusculas_nao_contam_como_consoantes():
    assert select_words("AEIOU", 0) == ["AEIOU"]


def test_r1_vogais_mistas_maiusculas_minusculas_nao_contam():
    assert select_words("AeIoU", 0) == ["AeIoU"]


def test_r1_consoantes_maiusculas_sao_contadas():
    # "BCD" tem 3 consoantes
    assert select_words("BCD", 3) == ["BCD"]


def test_r1_consoantes_minusculas_sao_contadas():
    assert select_words("bcd", 3) == ["bcd"]


def test_r1_letra_y_e_tratada_como_consoante():
    # "y" não está na lista de vogais -> consoante
    assert select_words("y", 1) == ["y"]


def test_r1_contagem_mista_maiuscula_minuscula():
    # "Mary": M, r, y são consoantes (3); a, a... só 'a' é vogal
    assert select_words("Mary", 3) == ["Mary"]


# ---------------------------------------------------------------------------
# R1 - Valores-limite de n
# ---------------------------------------------------------------------------

def test_r1_n_zero_retorna_palavras_somente_com_vogais():
    assert select_words("a e i o u bcd", 0) == ["a", "e", "i", "o", "u"]


def test_r1_n_um_inclui_palavra_com_exatamente_uma_consoante():
    assert select_words("a b cd", 1) == ["b"]


def test_r1_n_maior_que_tamanho_da_palavra_retorna_vazio():
    assert select_words("abc", 10) == []


def test_r1_n_igual_ao_tamanho_da_palavra_todas_consoantes():
    assert select_words("xyz", 3) == ["xyz"]


def test_r1_n_menor_que_consoantes_nao_inclui():
    # "strength" tem 6 consoantes; n=5 não deve incluir
    assert select_words("strength", 5) == []


def test_r1_n_igual_a_consoantes_inclui():
    assert select_words("strength", 6) == ["strength"]


def test_r1_n_negativo_retorna_lista_vazia():
    # Comportamento atual: nenhuma contagem é negativa
    assert select_words("Mary had a little lamb", -1) == []


# ---------------------------------------------------------------------------
# R1 - Entradas com um único caractere e palavra vazia implícita
# ---------------------------------------------------------------------------

def test_r1_um_caractere_consoante_com_n_um():
    assert select_words("b", 1) == ["b"]


def test_r1_um_caractere_vogal_com_n_zero():
    assert select_words("a", 0) == ["a"]


def test_r1_um_caractere_vogal_com_n_um_retorna_vazio():
    assert select_words("a", 1) == []


# ---------------------------------------------------------------------------
# R1 - Palavras repetidas são preservadas (não há deduplicação)
# ---------------------------------------------------------------------------

def test_r1_palavras_repetidas_sao_preservadas():
    assert select_words("lamb lamb lamb", 3) == ["lamb", "lamb", "lamb"]


# ---------------------------------------------------------------------------
# R1 - Nenhuma palavra corresponde
# ---------------------------------------------------------------------------

def test_r1_nenhuma_palavra_corresponde_retorna_lista_vazia():
    assert select_words("simple white space", 10) == []
