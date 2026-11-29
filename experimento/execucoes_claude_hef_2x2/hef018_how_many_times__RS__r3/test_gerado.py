import pytest

from alvo import how_many_times


# R1 — Contagem de ocorrências sobrepostas conforme a docstring


def test_r1_string_vazia_retorna_zero():
    assert how_many_times('', 'a') == 0


def test_r1_exemplo_aaa_com_a_retorna_tres():
    assert how_many_times('aaa', 'a') == 3


def test_r1_exemplo_aaaa_com_aa_retorna_tres_com_sobreposicao():
    assert how_many_times('aaaa', 'aa') == 3


# R1 — Caminhos do laço for (range(len(string) - len(substring) + 1))


def test_r1_substring_maior_que_string_retorna_zero():
    # range fica vazio quando len(string) - len(substring) + 1 <= 0
    assert how_many_times('a', 'aa') == 0


def test_r1_substring_com_tamanho_igual_a_string_iguais_retorna_um():
    # Valor-limite: len(string) - len(substring) + 1 == 1
    assert how_many_times('abc', 'abc') == 1


def test_r1_substring_com_tamanho_igual_a_string_diferentes_retorna_zero():
    assert how_many_times('abc', 'abd') == 0


def test_r1_substring_vazia_retorna_len_string_mais_um():
    # Caminho com substring vazia: slice vazio é igual a '' em cada posição
    assert how_many_times('abc', '') == 4


def test_r1_ambas_vazias_retorna_um():
    # range(1): i=0, string[0:0] == ''
    assert how_many_times('', '') == 1


def test_r1_substring_vazia_com_string_vazia_nao_negativo():
    assert how_many_times('', '') >= 0


# R1 — Caminho do if (comparação de fatia com substring)


def test_r1_nenhuma_ocorrencia_retorna_zero():
    assert how_many_times('abcdef', 'xyz') == 0


def test_r1_ocorrencia_unica_no_inicio():
    assert how_many_times('abcdef', 'abc') == 1


def test_r1_ocorrencia_unica_no_fim():
    assert how_many_times('abcdef', 'def') == 1


def test_r1_ocorrencia_unica_no_meio():
    assert how_many_times('abcdef', 'cd') == 1


def test_r1_ocorrencias_nao_sobrepostas():
    assert how_many_times('abcabcabc', 'abc') == 3


def test_r1_ocorrencias_sobrepostas_padrao_abab():
    # 'abababa' com 'aba': posições 0, 2, 4
    assert how_many_times('abababa', 'aba') == 3


def test_r1_diferenca_de_caixa_nao_conta():
    assert how_many_times('AaAa', 'aa') == 0


def test_r1_caracteres_repetidos_diferentes_da_substring():
    assert how_many_times('bbbb', 'a') == 0


def test_r1_substring_um_caractere_em_string_com_varias_ocorrencias():
    assert how_many_times('banana', 'a') == 3


def test_r1_substring_igual_a_string_longa_sem_sobreposicao():
    assert how_many_times('xyz' * 3, 'xyz') == 3


def test_r1_substring_com_espacos():
    assert how_many_times('a a a', ' ') == 2


def test_r1_string_com_caracteres_unicode():
    assert how_many_times('ááá', 'á') == 3


def test_r1_string_com_caracteres_unicode_sobrepostos():
    assert how_many_times('ááááá', 'áá') == 4


# R1 — Entradas inválidas (o código não as trata explicitamente)


def test_r1_string_none_levanta_type_error():
    with pytest.raises(TypeError):
        how_many_times(None, 'a')


def test_r1_substring_none_levanta_type_error():
    with pytest.raises(TypeError):
        how_many_times('abc', None)


def test_r1_string_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        how_many_times(123, 'a')
