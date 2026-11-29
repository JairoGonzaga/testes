import pytest
from alvo import filter_by_substring


# R1 — Filtrar lista de strings mantendo apenas as que contêm a substring


def test_r1_lista_vazia_retorna_lista_vazia():
    assert filter_by_substring([], 'a') == []


def test_r1_exemplo_da_docstring():
    assert filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a') == ['abc', 'bacd', 'array']


def test_r1_nenhuma_string_contem_substring_retorna_vazia():
    assert filter_by_substring(['abc', 'bacd', 'cde'], 'z') == []


def test_r1_todas_strings_contem_substring():
    assert filter_by_substring(['a', 'ba', 'aaa'], 'a') == ['a', 'ba', 'aaa']


def test_r1_preserva_ordem_original():
    assert filter_by_substring(['xa', 'ax', 'bab'], 'a') == ['xa', 'ax', 'bab']


def test_r1_preserva_duplicatas():
    assert filter_by_substring(['a', 'b', 'a'], 'a') == ['a', 'a']


def test_r1_substring_vazia_retorna_todas_as_strings():
    # 'x' in s é verdadeiro para qualquer s quando x == ''
    assert filter_by_substring(['abc', '', 'xyz'], '') == ['abc', '', 'xyz']


def test_r1_substring_vazia_com_lista_vazia():
    assert filter_by_substring([], '') == []


def test_r1_string_vazia_na_lista_so_casa_com_substring_vazia():
    assert filter_by_substring(['', 'a'], 'a') == ['a']
    assert filter_by_substring(['', 'a'], '') == ['', 'a']


def test_r1_substring_igual_a_string_inteira():
    assert filter_by_substring(['abc', 'abd'], 'abc') == ['abc']


def test_r1_substring_maior_que_a_string_nao_casa():
    assert filter_by_substring(['ab', 'a'], 'abc') == []


def test_r1_substring_no_inicio_meio_e_fim():
    assert filter_by_substring(['abx', 'xab', 'xaby'], 'ab') == ['abx', 'xab', 'xaby']


def test_r1_diferencia_maiusculas_e_minusculas():
    assert filter_by_substring(['ABC', 'abc'], 'a') == ['abc']
    assert filter_by_substring(['ABC', 'abc'], 'A') == ['ABC']


def test_r1_substring_multicaracter_exige_sequencia_contigua():
    assert filter_by_substring(['abc', 'acb', 'xabcx'], 'bc') == ['abc', 'xabcx']


def test_r1_caracteres_unicode():
    assert filter_by_substring(['café', 'cha', 'ção'], 'ç') == ['ção']


def test_r1_espacos_sao_caracteres_comuns():
    assert filter_by_substring(['a b', 'ab', ' '], ' ') == ['a b', ' ']


def test_r1_lista_com_um_elemento_que_casa():
    assert filter_by_substring(['hello'], 'ell') == ['hello']


def test_r1_lista_com_um_elemento_que_nao_casa():
    assert filter_by_substring(['hello'], 'xyz') == []


def test_r1_retorna_nova_lista_nao_altera_entrada():
    entrada = ['a', 'b', 'ab']
    copia = list(entrada)
    resultado = filter_by_substring(entrada, 'a')
    assert resultado == ['a', 'ab']
    assert entrada == copia
    assert resultado is not entrada


def test_r1_retorna_tipo_lista():
    assert isinstance(filter_by_substring(['a'], 'a'), list)
    assert isinstance(filter_by_substring([], 'a'), list)


def test_r1_entrada_nao_string_none_na_lista_levanta_erro():
    # Comportamento atual: 'a' in None levanta TypeError
    with pytest.raises(TypeError):
        filter_by_substring([None], 'a')


def test_r1_substring_none_levanta_erro_com_lista_nao_vazia():
    # Comportamento atual: None in 'abc' levanta TypeError
    with pytest.raises(TypeError):
        filter_by_substring(['abc'], None)


def test_r1_substring_none_com_lista_vazia_nao_levanta_erro():
    # Sem iteração, o operador 'in' nunca é avaliado
    assert filter_by_substring([], None) == []


def test_r1_elemento_inteiro_na_lista_levanta_erro():
    # Comportamento atual: 'a' in 1 levanta TypeError
    with pytest.raises(TypeError):
        filter_by_substring([1, 'a'], 'a')


def test_r1_substring_inteira_levanta_erro():
    # Comportamento atual: 1 in 'abc' levanta TypeError
    with pytest.raises(TypeError):
        filter_by_substring(['abc'], 1)
