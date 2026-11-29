import pytest
from alvo import select_words


# R1 — Retorna, na ordem de aparição, as palavras de s que contêm exatamente n consoantes.

def test_r1_exemplo_little_com_4_consoantes():
    assert select_words("Mary had a little lamb", 4) == ["little"]


def test_r1_exemplo_mary_e_lamb_com_3_consoantes():
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]


def test_r1_nenhuma_palavra_com_n_consoantes_retorna_lista_vazia():
    assert select_words("simple white space", 2) == []


def test_r1_exemplo_world_com_4_consoantes():
    assert select_words("Hello world", 4) == ["world"]


def test_r1_exemplo_uncle_com_3_consoantes():
    assert select_words("Uncle sam", 3) == ["Uncle"]


def test_r1_preserva_ordem_de_aparicao():
    # Duas palavras com 3 consoantes, em ordem específica
    assert select_words("lamb Mary", 3) == ["lamb", "Mary"]
    assert select_words("Mary lamb", 3) == ["Mary", "lamb"]


def test_r1_conta_apenas_consoantes_nao_vogais():
    # "aeiou" tem 0 consoantes; "bcd" tem 3
    assert select_words("aeiou bcd", 0) == ["aeiou"]
    assert select_words("aeiou bcd", 3) == ["bcd"]


def test_r1_palavra_com_apenas_vogais_tem_zero_consoantes():
    assert select_words("aei", 0) == ["aei"]


def test_r1_maiusculas_e_minusculas_contam_igual():
    assert select_words("BCD bcd", 3) == ["BCD", "bcd"]


def test_r1_todas_as_palavras_correspondem():
    assert select_words("bcd fgh jkl", 3) == ["bcd", "fgh", "jkl"]


def test_r1_palavra_repetida_aparece_todas_as_vezes():
    assert select_words("lamb lamb", 3) == ["lamb", "lamb"]


# R1 (fronteira) — Entrada vazia retorna lista vazia.

def test_r1_string_vazia_retorna_lista_vazia():
    assert select_words("", 3) == []


def test_r1_string_vazia_com_n_zero_retorna_lista_vazia():
    assert select_words("", 0) == []


# R1 (fronteira) — Valores de n nos extremos.

def test_r1_n_zero_seleciona_palavras_so_com_vogais():
    assert select_words("aa bcd ee", 0) == ["aa", "ee"]


def test_r1_n_maior_que_qualquer_palavra_retorna_lista_vazia():
    assert select_words("Mary had a little lamb", 10) == []


def test_r1_palavra_com_n_consoantes_exatas_e_nao_mais_nem_menos():
    # "strength" tem 6 consoantes; n=5 e n=7 não devem selecioná-la
    assert select_words("strength", 5) == []
    assert select_words("strength", 7) == []
    assert select_words("strength", 6) == ["strength"]


# R1 (espaços) — Entrada contém apenas letras e espaços.

def test_r1_espacos_multiplos_nao_geram_palavras_vazias():
    assert select_words("bcd   fgh", 3) == ["bcd", "fgh"]


def test_r1_espacos_no_inicio_e_fim_sao_ignorados():
    assert select_words("   bcd  ", 3) == ["bcd"]


def test_r1_somente_espacos_retorna_lista_vazia():
    assert select_words("     ", 0) == []
