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
# R1 - Entrada vazia: deve retornar lista vazia
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_lista_vazia():
    assert select_words("", 3) == []


def test_r1_string_vazia_com_n_zero_retorna_lista_vazia():
    assert select_words("", 0) == []


def test_r1_somente_espacos_retorna_lista_vazia():
    assert select_words("   ", 2) == []


# ---------------------------------------------------------------------------
# R1 - Caminho do laço externo: string sem palavras / com múltiplos espaços
# ---------------------------------------------------------------------------

def test_r1_multiplos_espacos_entre_palavras_sao_ignorados():
    assert select_words("Mary   had   a   little   lamb", 3) == ["Mary", "lamb"]


def test_r1_espacos_no_inicio_e_fim_sao_ignorados():
    assert select_words("   Hello world   ", 4) == ["world"]


# ---------------------------------------------------------------------------
# R1 - Contagem de consoantes: if word[i].lower() not in vogais
# ---------------------------------------------------------------------------

def test_r1_palavra_somente_vogais_tem_zero_consoantes():
    assert select_words("aeiou", 0) == ["aeiou"]


def test_r1_palavra_somente_vogais_nao_casa_com_n_positivo():
    assert select_words("aeiou", 1) == []


def test_r1_vogais_maiusculas_nao_contam_como_consoantes():
    assert select_words("AEIOU", 0) == ["AEIOU"]


def test_r1_vogais_mistas_maiusculas_minusculas_nao_contam():
    assert select_words("AeIoU", 0) == ["AeIoU"]


def test_r1_consoantes_maiusculas_sao_contadas():
    assert select_words("BCD", 3) == ["BCD"]


def test_r1_consoante_unica_conta_como_uma():
    assert select_words("b", 1) == ["b"]


def test_r1_vogal_unica_conta_como_zero():
    assert select_words("a", 0) == ["a"]


def test_r1_letra_y_e_tratada_como_consoante():
    # 'y' não está na lista de vogais, portanto é consoante
    assert select_words("y", 1) == ["y"]
    assert select_words("y", 0) == []


# ---------------------------------------------------------------------------
# R1 - Valores-limite de n (fronteira de igualdade: == n)
# ---------------------------------------------------------------------------

def test_r1_n_zero_seleciona_palavras_so_com_vogais():
    assert select_words("a ei bcd", 0) == ["a", "ei"]


def test_r1_n_um_maior_que_zero_nao_inclui_palavra_sem_consoantes():
    assert select_words("aa b", 1) == ["b"]


def test_r1_n_maior_que_tamanho_da_palavra_nao_seleciona():
    assert select_words("abc", 10) == []


def test_r1_n_igual_ao_tamanho_da_palavra_todas_consoantes():
    assert select_words("bcd", 3) == ["bcd"]


def test_r1_n_um_abaixo_do_numero_de_consoantes_nao_seleciona():
    # "little" tem 4 consoantes (l, t, l, t); com n=3 não deve aparecer
    assert select_words("little", 3) == []


def test_r1_n_um_acima_do_numero_de_consoantes_nao_seleciona():
    assert select_words("little", 5) == []


def test_r1_n_exatamente_igual_ao_numero_de_consoantes_seleciona():
    assert select_words("little", 4) == ["little"]


# ---------------------------------------------------------------------------
# R1 - Ordem de aparecimento preservada
# ---------------------------------------------------------------------------

def test_r1_preserva_ordem_de_aparecimento():
    assert select_words("bcd fgh jkl", 3) == ["bcd", "fgh", "jkl"]


def test_r1_ordem_nao_depende_de_ordenacao_alfabetica():
    assert select_words("zzz aaa mmm", 3) == ["zzz", "mmm"]


# ---------------------------------------------------------------------------
# R1 - Palavras repetidas são incluídas cada ocorrência
# ---------------------------------------------------------------------------

def test_r1_palavras_repetidas_sao_incluidas_todas_as_vezes():
    assert select_words("bcd bcd bcd", 3) == ["bcd", "bcd", "bcd"]


# ---------------------------------------------------------------------------
# R1 - Caminho do if (n_consonants == n) falso para todas as palavras
# ---------------------------------------------------------------------------

def test_r1_nenhuma_palavra_satisfaz_retorna_lista_vazia():
    assert select_words("aaa eee iii", 2) == []


def test_r1_apenas_algumas_palavras_satisfazem():
    assert select_words("bcd ae fgh", 3) == ["bcd", "fgh"]


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_n_negativo_nao_seleciona_nada():
    assert select_words("Mary had a little lamb", -1) == []


def test_r1_n_nao_inteiro_float_igual_ao_inteiro_seleciona():
    # 3.0 == 3 em Python, então o código seleciona normalmente
    assert select_words("Mary had a little lamb", 3.0) == ["Mary", "lamb"]


def test_r1_n_nao_inteiro_float_fracionario_nao_seleciona():
    assert select_words("Mary had a little lamb", 3.5) == []


def test_r1_s_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        select_words(None, 2)


def test_r1_n_none_nao_seleciona_nada():
    assert select_words("Mary had a little lamb", None) == []


def test_r1_s_nao_string_levanta_attribute_error():
    with pytest.raises(AttributeError):
        select_words(123, 2)
