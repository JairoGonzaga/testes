import pytest
from alvo import select_words


# R1 — Retorna, na ordem em que aparecem, as palavras com exatamente n consoantes.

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


def test_r1_preserva_ordem_de_aparicao_das_palavras():
    # "bcd" (3 consoantes), "fgh" (3 consoantes), "xyz" (3 consoantes) na ordem da string
    assert select_words("bcd xyz fgh", 3) == ["bcd", "xyz", "fgh"]


def test_r1_palavra_com_mais_consoantes_que_n_nao_entra():
    # "strength" tem 6 consoantes; não deve aparecer para n=3
    assert select_words("strength ab", 3) == []


def test_r1_palavra_com_menos_consoantes_que_n_nao_entra():
    # "ae" tem 0 consoantes; não deve aparecer para n=1
    assert select_words("ae", 1) == []


# R1 — Entrada vazia retorna lista vazia.

def test_r1_string_vazia_retorna_lista_vazia():
    assert select_words("", 3) == []


def test_r1_string_vazia_com_n_zero_retorna_lista_vazia():
    assert select_words("", 0) == []


# R1 — Contagem de consoantes independe de maiúsculas/minúsculas (letras e espaços apenas).

def test_r1_contagem_de_consoantes_ignora_caixa():
    # "MARY" e "mary" têm ambas 3 consoantes (M, R, Y)
    assert select_words("MARY mary", 3) == ["MARY", "mary"]


def test_r1_vogais_nao_contam_como_consoantes():
    # "aeiou" tem 0 consoantes
    assert select_words("aeiou", 0) == ["aeiou"]


# R1 — Fronteiras de n.

def test_r1_n_zero_seleciona_palavras_apenas_com_vogais():
    assert select_words("aa bcd ee", 0) == ["aa", "ee"]


def test_r1_n_maior_que_qualquer_palavra_retorna_lista_vazia():
    assert select_words("abc def", 10) == []


# R1 — Espaços múltiplos e bordas não geram palavras espúrias.

def test_r1_espacos_extras_nao_geram_palavras_vazias():
    assert select_words("  Mary   had  ", 3) == ["Mary"]
