import pytest

from alvo import how_many_times


# R1 — Contagem de ocorrências sobrepostas conforme a docstring


def test_r1_docstring_string_vazia_retorna_zero():
    assert how_many_times('', 'a') == 0


def test_r1_docstring_aaa_com_a_retorna_tres():
    assert how_many_times('aaa', 'a') == 3


def test_r1_docstring_aaaa_com_aa_retorna_tres_sobreposto():
    assert how_many_times('aaaa', 'aa') == 3


# R1 — Caminhos do laço e valores-limite do range(len(string) - len(substring) + 1)


def test_r1_string_e_substring_identicas_retorna_um():
    assert how_many_times('abc', 'abc') == 1


def test_r1_substring_maior_que_string_retorna_zero():
    # range fica vazio quando len(substring) > len(string)
    assert how_many_times('ab', 'abc') == 0


def test_r1_substring_com_um_caractere_sem_ocorrencia_retorna_zero():
    assert how_many_times('abc', 'z') == 0


def test_r1_substring_vazia_retorna_comprimento_mais_um():
    # string[i:i] == '' para todo i em range(len(string) + 1)
    assert how_many_times('abc', '') == 4


def test_r1_substring_vazia_em_string_vazia_retorna_um():
    assert how_many_times('', '') == 1


def test_r1_ocorrencia_no_inicio_e_no_fim():
    # limite inferior (i = 0) e limite superior (i = len - len(sub))
    assert how_many_times('abxab', 'ab') == 2


def test_r1_ocorrencia_unica_no_final_da_string():
    assert how_many_times('xxxab', 'ab') == 1


def test_r1_ocorrencia_unica_no_inicio_da_string():
    assert how_many_times('abxxx', 'ab') == 1


def test_r1_ocorrencias_nao_sobrepostas():
    assert how_many_times('abababab', 'ab') == 4


def test_r1_ocorrencias_sobrepostas_padrao_aba():
    assert how_many_times('ababa', 'aba') == 2


def test_r1_ocorrencias_sobrepostas_longas():
    assert how_many_times('aaaaaa', 'aaa') == 4


def test_r1_diferencia_maiusculas_e_minusculas():
    assert how_many_times('aAaA', 'a') == 2
    assert how_many_times('aAaA', 'A') == 2


def test_r1_substring_parcialmente_presente_nao_conta():
    assert how_many_times('abcab', 'abd') == 0


def test_r1_caracteres_especiais_e_espacos():
    assert how_many_times('a b a b', 'a ') == 2


def test_r1_substring_igual_a_string_menos_um_caractere():
    assert how_many_times('aaaa', 'aaa') == 2


# R1 — Entradas inválidas: o código não as trata explicitamente,
# então o comportamento atual é o de propagar o erro do Python.


def test_r1_string_none_levanta_type_error():
    with pytest.raises(TypeError):
        how_many_times(None, 'a')


def test_r1_substring_none_levanta_type_error():
    with pytest.raises(TypeError):
        how_many_times('abc', None)


def test_r1_string_inteira_levanta_type_error():
    with pytest.raises(TypeError):
        how_many_times(123, 'a')
