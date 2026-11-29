import pytest

from alvo import how_many_times


# ---------------------------------------------------------------------------
# R1 - Contagem de ocorrências, incluindo sobreposição (exemplos da docstring)
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_zero():
    assert how_many_times('', 'a') == 0


def test_r1_string_somente_com_a_substring_conta_sobreposicoes():
    assert how_many_times('aaa', 'a') == 3


def test_r1_substring_de_dois_caracteres_conta_sobreposicoes():
    assert how_many_times('aaaa', 'aa') == 3


# ---------------------------------------------------------------------------
# R1 - Caminhos do laço e do if (match / não match)
# ---------------------------------------------------------------------------

def test_r1_nenhuma_ocorrencia_retorna_zero():
    assert how_many_times('abcdef', 'xyz') == 0


def test_r1_ocorrencia_unica_no_inicio():
    assert how_many_times('abcdef', 'abc') == 1


def test_r1_ocorrencia_unica_no_fim():
    assert how_many_times('abcdef', 'def') == 1


def test_r1_ocorrencia_unica_no_meio():
    assert how_many_times('abcdef', 'cd') == 1


def test_r1_ocorrencias_separadas_sem_sobreposicao():
    assert how_many_times('abcabcabc', 'abc') == 3


def test_r1_ocorrencias_separadas_com_nao_ocorrencias_intercaladas():
    assert how_many_times('abxabyab', 'ab') == 3


# ---------------------------------------------------------------------------
# R1 - Valores-limite do range(len(string) - len(substring) + 1)
# ---------------------------------------------------------------------------

def test_r1_substring_igual_a_string_retorna_um():
    # len(string) - len(substring) + 1 == 1 -> uma única iteração
    assert how_many_times('abc', 'abc') == 1


def test_r1_substring_um_caractere_maior_que_string_retorna_zero():
    # len(string) - len(substring) + 1 == 0 -> laço não executa
    assert how_many_times('abc', 'abcd') == 0


def test_r1_substring_muito_maior_que_string_retorna_zero():
    assert how_many_times('a', 'abcdef') == 0


def test_r1_string_e_substring_vazias_retorna_um():
    # len('') - len('') + 1 == 1 -> uma iteração; ''[0:0] == '' -> conta 1
    assert how_many_times('', '') == 1


def test_r1_substring_vazia_em_string_nao_vazia_conta_posicoes():
    # len('abc') - 0 + 1 == 4 iterações; cada fatia vazia == '' -> 4
    assert how_many_times('abc', '') == 4


def test_r1_substring_com_um_caractere_nao_presente_em_string_unitaria():
    assert how_many_times('a', 'b') == 0


def test_r1_substring_com_um_caractere_presente_em_string_unitaria():
    assert how_many_times('a', 'a') == 1


# ---------------------------------------------------------------------------
# R1 - Sensibilidade a maiúsculas/minúsculas e tipos de caracteres
# ---------------------------------------------------------------------------

def test_r1_comparacao_e_sensivel_a_maiusculas():
    assert how_many_times('aAaA', 'a') == 2


def test_r1_caracteres_especiais_e_espacos_sao_contados():
    assert how_many_times('a b a b', ' ') == 3


def test_r1_unicode_e_contado_corretamente():
    assert how_many_times('ááá', 'á') == 3


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual: propagação de erro do Python)
# ---------------------------------------------------------------------------

def test_r1_string_none_levanta_type_error():
    with pytest.raises(TypeError):
        how_many_times(None, 'a')


def test_r1_substring_none_levanta_type_error():
    with pytest.raises(TypeError):
        how_many_times('abc', None)


def test_r1_string_inteira_levanta_type_error():
    with pytest.raises(TypeError):
        how_many_times(123, 'a')
