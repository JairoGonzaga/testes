import pytest
from alvo import select_words


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_exemplo_mary_had_4_consoantes():
    assert select_words("Mary had a little lamb", 4) == ["little"]


def test_r1_exemplo_mary_had_3_consoantes():
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]


def test_r1_exemplo_sem_correspondencia_retorna_lista_vazia():
    assert select_words("simple white space", 2) == []


def test_r1_exemplo_hello_world_4_consoantes():
    assert select_words("Hello world", 4) == ["world"]


def test_r1_exemplo_uncle_sam_3_consoantes():
    assert select_words("Uncle sam", 3) == ["Uncle"]


# ---------------------------------------------------------------------------
# R1 - Entrada vazia: deve retornar lista vazia
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_lista_vazia():
    assert select_words("", 0) == []


def test_r1_string_vazia_com_n_positivo_retorna_lista_vazia():
    assert select_words("", 3) == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert select_words("   ", 2) == []


# ---------------------------------------------------------------------------
# R1 - Contagem de consoantes: valores-limite de n
# ---------------------------------------------------------------------------

def test_r1_n_zero_seleciona_palavras_so_com_vogais():
    # "aeiou" tem 0 consoantes; "bca" tem 2
    assert select_words("aeiou bca", 0) == ["aeiou"]


def test_r1_n_zero_sem_palavras_so_com_vogais_retorna_vazio():
    assert select_words("bca xyz", 0) == []


def test_r1_n_maior_que_tamanho_de_qualquer_palavra_retorna_vazio():
    assert select_words("ab cd", 10) == []


def test_r1_n_igual_ao_tamanho_da_palavra_com_todas_consoantes():
    assert select_words("xyz", 3) == ["xyz"]


def test_r1_n_um_menos_que_consoantes_nao_seleciona():
    # "xyz" tem 3 consoantes, n=2 nao deve selecionar
    assert select_words("xyz", 2) == []


def test_r1_n_um_mais_que_consoantes_nao_seleciona():
    assert select_words("xyz", 4) == []


# ---------------------------------------------------------------------------
# R1 - Consoantes vs. vogais: fronteira do conjunto de vogais
# ---------------------------------------------------------------------------

def test_r1_vogais_minusculas_nao_contam_como_consoantes():
    # "aei" -> 0 consoantes
    assert select_words("aei", 0) == ["aei"]


def test_r1_vogais_maiusculas_nao_contam_como_consoantes():
    # "AEIOU" -> 0 consoantes (lower() aplicado)
    assert select_words("AEIOU", 0) == ["AEIOU"]


def test_r1_mistura_de_caixa_em_vogais():
    # "aEiOu" -> 0 consoantes
    assert select_words("aEiOu", 0) == ["aEiOu"]


def test_r1_y_conta_como_consoante():
    # "y" nao esta na lista de vogais -> consoante
    assert select_words("y", 1) == ["y"]


def test_r1_palavra_com_y_e_vogais():
    # "ayeo" -> consoantes: y -> 1
    assert select_words("ayeo", 1) == ["ayeo"]


def test_r1_consoante_maiuscula_e_contada():
    # "B" -> lower "b" nao esta em vogais -> 1 consoante
    assert select_words("B", 1) == ["B"]


def test_r1_consoantes_com_caixa_mista_sao_contadas():
    # "BcD" -> 3 consoantes
    assert select_words("BcD", 3) == ["BcD"]


# ---------------------------------------------------------------------------
# R1 - Ordem de aparicao preservada
# ---------------------------------------------------------------------------

def test_r1_ordem_de_aparicao_e_preservada():
    # "bcd" e "fgh" ambas tem 3 consoantes, na ordem original
    assert select_words("fgh bcd", 3) == ["fgh", "bcd"]


def test_r1_ordem_preservada_com_varias_palavras_validas():
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]


# ---------------------------------------------------------------------------
# R1 - Separacao por espacos (s.split())
# ---------------------------------------------------------------------------

def test_r1_multiplos_espacos_entre_palavras_sao_ignorados():
    assert select_words("Hello    world", 4) == ["world"]


def test_r1_espacos_no_inicio_e_fim_sao_ignorados():
    assert select_words("   Hello world   ", 4) == ["world"]


def test_r1_palavra_unica_sem_espacos():
    assert select_words("world", 4) == ["world"]


# ---------------------------------------------------------------------------
# R1 - Palavra com uma unica letra
# ---------------------------------------------------------------------------

def test_r1_palavra_de_uma_letra_consoante():
    assert select_words("b", 1) == ["b"]


def test_r1_palavra_de_uma_letra_vogal():
    assert select_words("a", 0) == ["a"]


def test_r1_palavra_de_uma_letra_vogal_nao_seleciona_com_n_um():
    assert select_words("a", 1) == []


# ---------------------------------------------------------------------------
# R1 - Nenhuma palavra corresponde / todas correspondem
# ---------------------------------------------------------------------------

def test_r1_todas_as_palavras_correspondem():
    assert select_words("bcd fgh", 3) == ["bcd", "fgh"]


def test_r1_nenhuma_palavra_corresponde():
    assert select_words("aaa eee", 1) == []
