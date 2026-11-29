import pytest

from alvo import how_many_times


# R1 — Contagem de ocorrências com sobreposição, conforme a docstring


def test_r1_docstring_string_vazia():
    assert how_many_times('', 'a') == 0


def test_r1_docstring_todas_as_letras_iguais():
    assert how_many_times('aaa', 'a') == 3


def test_r1_docstring_sobreposicao_de_dois_caracteres():
    assert how_many_times('aaaa', 'aa') == 3


# R1 — Caminhos e valores-limite do laço (range(len(string) - len(substring) + 1))


def test_r1_substring_maior_que_string_retorna_zero():
    # range fica vazio: len(string) - len(substring) + 1 <= 0
    assert how_many_times('a', 'aa') == 0


def test_r1_substring_com_tamanho_igual_ao_da_string_com_match():
    # Limite: len(string) - len(substring) + 1 == 1 (uma única iteração)
    assert how_many_times('abc', 'abc') == 1


def test_r1_substring_com_tamanho_igual_ao_da_string_sem_match():
    assert how_many_times('abc', 'abd') == 0


def test_r1_substring_com_um_caractere_sem_ocorrencia():
    assert how_many_times('abc', 'z') == 0


def test_r1_substring_com_um_caractere_com_uma_ocorrencia():
    assert how_many_times('abc', 'b') == 1


def test_r1_substring_com_um_caractere_no_inicio():
    assert how_many_times('abc', 'a') == 1


def test_r1_substring_com_um_caractere_no_fim():
    assert how_many_times('abc', 'c') == 1


def test_r1_ocorrencias_nao_sobrepostas():
    assert how_many_times('abcabcabc', 'abc') == 3


def test_r1_ocorrencias_sobrepostas_de_padrao_alternado():
    # 'abababa' contém 'aba' em 0, 2 e 4
    assert how_many_times('abababa', 'aba') == 3


def test_r1_ocorrencias_parcialmente_sobrepostas_com_resto():
    # 'aabaa' com 'aa': posições 0 e 3
    assert how_many_times('aabaa', 'aa') == 2


def test_r1_string_sem_nenhuma_ocorrencia_de_substring_maior():
    assert how_many_times('abcdef', 'xyz') == 0


def test_r1_substring_vazia_retorna_tamanho_mais_um():
    # Com substring vazia, string[i:i] == '' em cada i de range(len+1)
    assert how_many_times('abc', '') == 4


def test_r1_substring_vazia_em_string_vazia():
    assert how_many_times('', '') == 1


def test_r1_diferenca_de_maiusculas_e_minusculas_importa():
    assert how_many_times('aAa', 'a') == 2


def test_r1_caracteres_especiais_e_espacos():
    assert how_many_times('a b a b', 'a ') == 2


def test_r1_entrada_string_longa_com_muitas_sobreposicoes():
    assert how_many_times('a' * 10, 'aaa') == 8
