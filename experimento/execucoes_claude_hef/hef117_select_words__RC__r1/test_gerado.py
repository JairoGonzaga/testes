import pytest
from alvo import select_words


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_exemplo_mary_had_little_lamb_n4():
    assert select_words("Mary had a little lamb", 4) == ["little"]


def test_r1_exemplo_mary_had_little_lamb_n3():
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]


def test_r1_exemplo_simple_white_space_n2_vazio():
    assert select_words("simple white space", 2) == []


def test_r1_exemplo_hello_world_n4():
    assert select_words("Hello world", 4) == ["world"]


def test_r1_exemplo_uncle_sam_n3():
    assert select_words("Uncle sam", 3) == ["Uncle"]


# ---------------------------------------------------------------------------
# R1 - Entrada vazia retorna lista vazia
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_lista_vazia():
    assert select_words("", 3) == []


def test_r1_string_vazia_com_n_zero_retorna_lista_vazia():
    assert select_words("", 0) == []


def test_r1_somente_espacos_retorna_lista_vazia():
    assert select_words("   ", 2) == []


# ---------------------------------------------------------------------------
# R1 - Ordem de aparecimento das palavras é preservada
# ---------------------------------------------------------------------------

def test_r1_preserva_ordem_de_aparicao():
    # "Mary" e "lamb" têm 3 consoantes cada, na ordem original
    assert select_words("lamb Mary", 3) == ["lamb", "Mary"]


def test_r1_preserva_ordem_com_varias_ocorrencias():
    assert select_words("bcd fgh bcd", 3) == ["bcd", "fgh", "bcd"]


# ---------------------------------------------------------------------------
# R1 - Contagem de consoantes: limites (0, 1, n exato vs. n+-1)
# ---------------------------------------------------------------------------

def test_r1_palavra_so_vogais_tem_zero_consoantes():
    assert select_words("aeiou", 0) == ["aeiou"]


def test_r1_palavra_so_vogais_nao_casa_com_um():
    assert select_words("aeiou", 1) == []


def test_r1_uma_consoante_casa_com_n_igual_a_1():
    assert select_words("b", 1) == ["b"]


def test_r1_uma_consoante_nao_casa_com_n_igual_a_0():
    assert select_words("b", 0) == []


def test_r1_uma_consoante_nao_casa_com_n_igual_a_2():
    assert select_words("b", 2) == []


def test_r1_n_exato_casa():
    assert select_words("strip", 4) == ["strip"]


def test_r1_n_um_a_menos_nao_casa():
    assert select_words("strip", 3) == []


def test_r1_n_um_a_mais_nao_casa():
    assert select_words("strip", 5) == []


# ---------------------------------------------------------------------------
# R1 - Vogais são exatamente a, e, i, o, u (case-insensitive)
# ---------------------------------------------------------------------------

def test_r1_vogais_minusculas_nao_contam_como_consoantes():
    assert select_words("aei", 0) == ["aei"]


def test_r1_vogais_maiusculas_nao_contam_como_consoantes():
    assert select_words("AEIOU", 0) == ["AEIOU"]


def test_r1_vogais_mistas_maiusculas_minusculas_nao_contam():
    assert select_words("AeIoU", 0) == ["AeIoU"]


def test_r1_letra_y_conta_como_consoante():
    # 'y' não está na lista de vogais -> consoante
    assert select_words("yy", 2) == ["yy"]


def test_r1_consoante_maiuscula_conta():
    assert select_words("BCD", 3) == ["BCD"]


def test_r1_mistura_case_consoantes_contam_igual():
    assert select_words("BcD", 3) == ["BcD"]


# ---------------------------------------------------------------------------
# R1 - Separação por espaços (split sem argumento)
# ---------------------------------------------------------------------------

def test_r1_multiplos_espacos_entre_palavras_sao_ignorados():
    assert select_words("bcd    fgh", 3) == ["bcd", "fgh"]


def test_r1_espacos_no_inicio_e_fim_sao_ignorados():
    assert select_words("   bcd   ", 3) == ["bcd"]


def test_r1_uma_unica_palavra_sem_espacos():
    assert select_words("bcdfgh", 6) == ["bcdfgh"]


# ---------------------------------------------------------------------------
# R1 - Nenhuma palavra casa com n -> lista vazia
# ---------------------------------------------------------------------------

def test_r1_nenhuma_palavra_casa_retorna_lista_vazia():
    assert select_words("simple white space", 2) == []


# ---------------------------------------------------------------------------
# R1 - Todas as palavras casam
# ---------------------------------------------------------------------------

def test_r1_todas_as_palavras_casam():
    assert select_words("bb cc dd", 2) == ["bb", "cc", "dd"]


# ---------------------------------------------------------------------------
# R1 - n = 0 com palavras que possuem consoantes
# ---------------------------------------------------------------------------

def test_r1_n_zero_nao_casa_palavras_com_consoantes():
    assert select_words("Mary had", 0) == []


# ---------------------------------------------------------------------------
# R1 - Comportamento com n negativo (código atual: nunca casa)
# ---------------------------------------------------------------------------

def test_r1_n_negativo_retorna_lista_vazia():
    assert select_words("Mary had a little lamb", -1) == []


# ---------------------------------------------------------------------------
# R1 - Comportamento com n não-inteiro (código atual não valida)
# ---------------------------------------------------------------------------

def test_r1_n_float_igual_ao_inteiro_casa():
    # 3 == 3.0 em Python, então a comparação funciona
    assert select_words("Mary had a little lamb", 3.0) == ["Mary", "lamb"]


def test_r1_n_float_fracionario_nao_casa():
    assert select_words("Mary had a little lamb", 3.5) == []


# ---------------------------------------------------------------------------
# R1 - Entrada inválida: None (código atual levanta AttributeError)
# ---------------------------------------------------------------------------

def test_r1_s_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        select_words(None, 3)


# ---------------------------------------------------------------------------
# R1 - Entrada inválida: s não-string (código atual levanta AttributeError)
# ---------------------------------------------------------------------------

def test_r1_s_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        select_words(123, 3)


# ---------------------------------------------------------------------------
# R1 - Tipo de retorno é sempre list
# ---------------------------------------------------------------------------

def test_r1_retorno_e_sempre_lista_quando_vazio():
    assert isinstance(select_words("", 1), list)


def test_r1_retorno_e_sempre_lista_quando_casa():
    assert isinstance(select_words("bcd", 3), list)


def test_r1_retorno_e_sempre_lista_quando_nao_casa():
    assert isinstance(select_words("aei", 3), list)
