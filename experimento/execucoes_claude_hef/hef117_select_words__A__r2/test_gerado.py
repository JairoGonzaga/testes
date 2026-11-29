import pytest
from alvo import select_words


# R1 — Retorna, em ordem, as palavras de s com exatamente n consoantes.

def test_r1_exemplo_little_com_4_consoantes():
    # "little" tem l,t,l,t = 4 consoantes
    assert select_words("Mary had a little lamb", 4) == ["little"]


def test_r1_exemplo_mary_e_lamb_com_3_consoantes():
    # "Mary" -> M,r,y = 3; "lamb" -> l,m,b = 3
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]


def test_r1_nenhuma_palavra_com_n_consoantes_retorna_lista_vazia():
    assert select_words("simple white space", 2) == []


def test_r1_exemplo_world_com_4_consoantes():
    # "world" -> w,r,l,d = 4
    assert select_words("Hello world", 4) == ["world"]


def test_r1_exemplo_uncle_com_3_consoantes():
    # "Uncle" -> n,c,l = 3; "sam" -> s,m = 2 (não selecionada)
    assert select_words("Uncle sam", 3) == ["Uncle"]


def test_r1_preserva_ordem_de_aparicao_das_palavras():
    # "bcd" e "fgh" ambas têm 3 consoantes; a ordem deve ser a da string
    assert select_words("bcd xyz fgh", 3) == ["bcd", "fgh"]


def test_r1_maiusculas_e_minusculas_sao_consoantes_igualmente():
    # "BCD" tem 3 consoantes, tal como "bcd"
    assert select_words("BCD", 3) == ["BCD"]


# R2 — Se s for vazia, retorna lista vazia.

def test_r2_string_vazia_retorna_lista_vazia():
    assert select_words("", 3) == []


def test_r2_string_vazia_com_n_zero_retorna_lista_vazia():
    assert select_words("", 0) == []


# R3 — Apenas consoantes contam; vogais não são consoantes.

def test_r3_palavra_so_com_vogais_nao_e_selecionada_para_n_positivo():
    # "aei" tem 0 consoantes
    assert select_words("aei", 1) == []


def test_r3_palavra_so_com_vogais_selecionada_quando_n_zero():
    # "aei" tem exatamente 0 consoantes
    assert select_words("aei", 0) == ["aei"]


def test_r3_vogais_maiusculas_nao_contam_como_consoantes():
    # "AEIOU" tem 0 consoantes
    assert select_words("AEIOU", 0) == ["AEIOU"]


# R4 — Fronteiras de n.

def test_r4_n_zero_seleciona_palavras_apenas_com_vogais():
    assert select_words("a bc e", 0) == ["a", "e"]


def test_r4_n_maior_que_tamanho_de_todas_as_palavras_retorna_vazio():
    assert select_words("abc de", 10) == []


def test_r4_n_igual_ao_numero_total_de_letras_consoantes_da_palavra():
    # "bcd" tem exatamente 3 consoantes
    assert select_words("bcd", 3) == ["bcd"]


def test_r4_n_um_seleciona_palavras_com_exatamente_uma_consoante():
    # "a" tem 0; "b" tem 1; "ab" tem 1
    assert select_words("a b ab", 1) == ["b", "ab"]


# R5 — Apenas letras e espaços na entrada; palavras são separadas por espaços.

def test_r5_multiplos_espacos_entre_palavras_sao_tratados_como_separadores():
    assert select_words("bcd   fgh", 3) == ["bcd", "fgh"]


def test_r5_apenas_espacos_retorna_lista_vazia():
    assert select_words("   ", 0) == []
