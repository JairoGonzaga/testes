import pytest

from alvo import how_many_times


# R1 — Contagem de ocorrências sobrepostas conforme a docstring


def test_r1_string_vazia_retorna_zero():
    # Caminho: laço não executa porque len(string) - len(substring) + 1 <= 0
    assert how_many_times('', 'a') == 0


def test_r1_exemplo_docstring_aaa_a_retorna_3():
    assert how_many_times('aaa', 'a') == 3


def test_r1_exemplo_docstring_aaaa_aa_retorna_3():
    # Ocorrências sobrepostas: índices 0, 1 e 2
    assert how_many_times('aaaa', 'aa') == 3


# R1 — Valores-limite do intervalo do laço (len(string) - len(substring) + 1)


def test_r1_substring_igual_a_string_retorna_1():
    # Limite: range(1) -> exatamente uma iteração
    assert how_many_times('abc', 'abc') == 1


def test_r1_substring_maior_que_string_retorna_0():
    # Limite: range(len - len(sub) + 1) com valor negativo -> zero iterações
    assert how_many_times('ab', 'abc') == 0


def test_r1_substring_um_caractere_maior_que_string_retorna_0():
    # Limite inferior imediatamente abaixo do caso válido
    assert how_many_times('a', 'ab') == 0


def test_r1_string_um_caractere_maior_que_substring_retorna_2_em_aa_a():
    # Limite: len(string) - len(substring) + 1 == 2 -> duas iterações
    assert how_many_times('aa', 'a') == 2


def test_r1_string_dois_caracteres_maior_que_substring():
    # len(string) - len(substring) + 1 == 3
    assert how_many_times('aaaa', 'a') == 4


# R1 — Comparação de igualdade do fatiamento (if ... == substring)


def test_r1_ocorrencia_unica_no_inicio():
    assert how_many_times('abcd', 'ab') == 1


def test_r1_ocorrencia_unica_no_fim():
    assert how_many_times('abcd', 'cd') == 1


def test_r1_ocorrencia_unica_no_meio():
    assert how_many_times('xabcx', 'abc') == 1


def test_r1_nenhuma_ocorrencia_retorna_zero():
    assert how_many_times('abcdef', 'xyz') == 0


def test_r1_substring_quase_igual_nao_conta():
    # Diferença de um caractere na última posição não deve contar
    assert how_many_times('abcabd', 'abc') == 1


def test_r1_comparacao_sensivel_a_maiusculas():
    assert how_many_times('aAaA', 'a') == 2
    assert how_many_times('aAaA', 'A') == 2


def test_r1_ocorrencias_separadas_nao_sobrepostas():
    assert how_many_times('abcabcabc', 'abc') == 3


def test_r1_ocorrencias_sobrepostas_padrao_abab():
    # 'abababa' com 'aba': índices 0, 2, 4
    assert how_many_times('abababa', 'aba') == 3


def test_r1_ocorrencias_sobrepostas_mesmo_caractere_longo():
    # 'aaaaa' com 'aaa': índices 0, 1, 2
    assert how_many_times('aaaaa', 'aaa') == 3


# R1 — Acumulador (times += 1) e retorno


def test_r1_contagem_acumula_todas_as_ocorrencias():
    assert how_many_times('a' * 10, 'a') == 10


def test_r1_contagem_com_muitas_ocorrencias_sobrepostas():
    assert how_many_times('a' * 6, 'aa') == 5


def test_r1_retorno_e_inteiro():
    resultado = how_many_times('aaa', 'a')
    assert isinstance(resultado, int)
    assert resultado == 3


# R1 — Entradas de borda


def test_r1_string_vazia_com_substring_vazia():
    # len(substring) == 0: range(len('') - 0 + 1) = range(1), compara '' == '' -> 1
    assert how_many_times('', '') == 1


def test_r1_string_nao_vazia_com_substring_vazia():
    # range(len('abc') + 1) = range(4), fatias vazias são iguais a '' -> 4
    assert how_many_times('abc', '') == 4


def test_r1_caracteres_especiais_e_unicode():
    assert how_many_times('ááá', 'á') == 3
    assert how_many_times('a b a b', ' b') == 2
    assert how_many_times('2024-2024', '2024') == 2


def test_r1_substring_com_espacos_nas_bordas():
    assert how_many_times('  a  ', ' a ') == 1
