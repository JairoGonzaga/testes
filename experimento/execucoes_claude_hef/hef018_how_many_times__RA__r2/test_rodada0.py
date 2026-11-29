import pytest

from alvo import how_many_times


# R1 — Contagem de ocorrências sobrepostas conforme a docstring


def test_r1_docstring_string_vazia_com_substring_de_um_caractere():
    # Exemplo da docstring: string vazia nunca contém a substring
    assert how_many_times('', 'a') == 0


def test_r1_docstring_tres_ocorrencias_de_um_caractere():
    # Exemplo da docstring
    assert how_many_times('aaa', 'a') == 3


def test_r1_docstring_ocorrencias_sobrepostas_de_dois_caracteres():
    # Exemplo da docstring: 'aa' aparece em 0, 1 e 2
    assert how_many_times('aaaa', 'aa') == 3


# R1 — Caminho do laço: ocorrências sem sobreposição


def test_r1_ocorrencia_unica_no_inicio():
    assert how_many_times('abcdef', 'abc') == 1


def test_r1_ocorrencia_unica_no_meio():
    assert how_many_times('xxabcxx', 'abc') == 1


def test_r1_ocorrencia_unica_no_fim():
    assert how_many_times('xxxabc', 'abc') == 1


def test_r1_ocorrencias_separadas_nao_sobrepostas():
    assert how_many_times('abcxabcxabc', 'abc') == 3


def test_r1_ocorrencias_sobrepostas_de_padrao_nao_uniforme():
    # 'aba' ocorre em 0 e 2 (sobreposição parcial pelo 'a' central)
    assert how_many_times('ababa', 'aba') == 2


# R1 — Caminho sem ocorrência (if nunca verdadeiro)


def test_r1_substring_ausente_retorna_zero():
    assert how_many_times('abcdef', 'xyz') == 0


def test_r1_substring_com_um_caractere_ausente_retorna_zero():
    assert how_many_times('aaaa', 'b') == 0


def test_r1_substring_quase_presente_retorna_zero():
    # Compara prefixos parciais: 'ab' não casa com 'ac'
    assert how_many_times('acacac', 'ab') == 0


# R1 — Valores-limite do intervalo range(len(string) - len(substring) + 1)


def test_r1_limite_substring_igual_a_string_com_match():
    # len(string) - len(substring) + 1 == 1 -> uma iteração, match
    assert how_many_times('abc', 'abc') == 1


def test_r1_limite_substring_igual_a_string_sem_match():
    # Uma iteração, sem match
    assert how_many_times('abc', 'abd') == 0


def test_r1_limite_substring_maior_que_string_retorna_zero():
    # len(string) - len(substring) + 1 <= 0 -> range vazio
    assert how_many_times('ab', 'abc') == 0


def test_r1_limite_substring_uma_unidade_maior_que_string_retorna_zero():
    # Fronteira imediatamente acima do tamanho da string
    assert how_many_times('aa', 'aaa') == 0


def test_r1_limite_substring_uma_unidade_menor_que_string():
    # Fronteira imediatamente abaixo: uma posição a mais de comparação
    assert how_many_times('aaa', 'aa') == 2


def test_r1_limite_ultima_posicao_valida_contada():
    # Ocorrência exatamente no último índice possível
    assert how_many_times('xxxab', 'ab') == 1


def test_r1_limite_primeira_posicao_valida_contada():
    # Ocorrência exatamente no índice 0
    assert how_many_times('abxx', 'ab') == 1


# R1 — Entradas de casos degenerados


def test_r1_string_e_substring_vazias_retorna_um():
    # len('') - len('') + 1 == 1 -> uma iteração; '' == '' -> conta 1
    assert how_many_times('', '') == 1


def test_r1_substring_vazia_em_string_nao_vazia():
    # len('abc') - 0 + 1 == 4 iterações; slice vazio == '' em todas -> 4
    assert how_many_times('abc', '') == 4


def test_r1_substring_vazia_em_string_de_um_caractere():
    assert how_many_times('a', '') == 2


# R1 — Sensibilidade a caixa e a caracteres (comparação exata)


def test_r1_comparacao_sensivel_a_maiusculas():
    assert how_many_times('AaAa', 'a') == 2


def test_r1_comparacao_sensivel_a_maiusculas_sem_match():
    assert how_many_times('AAAA', 'a') == 0


def test_r1_caracteres_unicode_comparados_exatamente():
    assert how_many_times('ááá', 'á') == 3


# R1 — Entradas não-string: comportamento atual


def test_r1_entrada_none_na_string_levanta_type_error():
    # len(None) não é suportado; o código atual propaga TypeError
    with pytest.raises(TypeError):
        how_many_times(None, 'a')


def test_r1_entrada_none_na_substring_levanta_type_error():
    with pytest.raises(TypeError):
        how_many_times('abc', None)


def test_r1_entrada_inteira_na_string_levanta_type_error():
    with pytest.raises(TypeError):
        how_many_times(123, 'a')
