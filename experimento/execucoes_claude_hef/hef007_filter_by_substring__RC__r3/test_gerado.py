import pytest
from alvo import filter_by_substring


# ---------------------------------------------------------------------------
# R1 — Filtra a lista de strings mantendo apenas as que contêm a substring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_lista_vazia():
    # Exemplo da docstring: lista vazia retorna lista vazia
    assert filter_by_substring([], 'a') == []


def test_r1_exemplo_docstring_filtra_por_a():
    # Exemplo da docstring: mantém apenas as strings que contêm 'a'
    entrada = ['abc', 'bacd', 'cde', 'array']
    assert filter_by_substring(entrada, 'a') == ['abc', 'bacd', 'array']


def test_r1_lista_vazia_com_substring_vazia():
    assert filter_by_substring([], '') == []


def test_r1_nenhuma_string_contem_substring():
    entrada = ['abc', 'bacd', 'cde']
    assert filter_by_substring(entrada, 'z') == []


def test_r1_todas_strings_contem_substring():
    entrada = ['abc', 'bacd', 'cabana']
    assert filter_by_substring(entrada, 'a') == ['abc', 'bacd', 'cabana']


def test_r1_substring_vazia_retorna_todas_as_strings():
    # '' in x é True para qualquer string, inclusive a vazia
    entrada = ['abc', '', 'cde']
    assert filter_by_substring(entrada, '') == ['abc', '', 'cde']


def test_r1_string_vazia_na_lista_so_e_mantida_com_substring_vazia():
    entrada = ['', 'a', 'b']
    assert filter_by_substring(entrada, 'a') == ['a']
    assert filter_by_substring(entrada, '') == ['', 'a', 'b']


def test_r1_substring_igual_a_string_inteira():
    entrada = ['abc', 'abcd', 'xabc']
    assert filter_by_substring(entrada, 'abc') == ['abc', 'abcd', 'xabc']


def test_r1_substring_maior_que_string():
    entrada = ['ab', 'a', 'abc']
    assert filter_by_substring(entrada, 'abc') == ['abc']


def test_r1_substring_no_inicio_meio_e_fim():
    entrada = ['xa', 'axb', 'bxa', 'bbb']
    assert filter_by_substring(entrada, 'a') == ['xa', 'axb', 'bxa']


def test_r1_comparacao_e_sensivel_a_maiusculas():
    entrada = ['Abc', 'abc', 'ABC']
    assert filter_by_substring(entrada, 'a') == ['abc']
    assert filter_by_substring(entrada, 'A') == ['Abc', 'ABC']


def test_r1_substring_multi_caractere():
    entrada = ['banana', 'bandana', 'cana', 'nab']
    assert filter_by_substring(entrada, 'ana') == ['banana', 'bandana', 'cana']


def test_r1_substring_com_espacos_e_caracteres_especiais():
    entrada = ['a b', 'ab', 'a.b', 'a\tb']
    assert filter_by_substring(entrada, ' ') == ['a b']
    assert filter_by_substring(entrada, '.') == ['a.b']
    assert filter_by_substring(entrada, '\t') == ['a\tb']


def test_r1_strings_repetidas_sao_mantidas_na_ordem():
    entrada = ['ab', 'cd', 'ab', 'ef', 'ab']
    assert filter_by_substring(entrada, 'ab') == ['ab', 'ab', 'ab']


def test_r1_preserva_ordem_original():
    entrada = ['zza', 'a', 'baa', 'ca']
    assert filter_by_substring(entrada, 'a') == ['zza', 'a', 'baa', 'ca']


def test_r1_unicode():
    entrada = ['café', 'chá', 'água', 'xyz']
    assert filter_by_substring(entrada, 'á') == ['chá', 'água']


def test_r1_nao_modifica_lista_de_entrada():
    entrada = ['abc', 'bcd', 'cde']
    copia = list(entrada)
    filter_by_substring(entrada, 'b')
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = ['abc', 'bcd']
    resultado = filter_by_substring(entrada, 'a')
    assert resultado is not entrada
    assert isinstance(resultado, list)


def test_r1_retorna_os_mesmos_objetos_string():
    s1, s2 = 'abc', 'bac'
    resultado = filter_by_substring([s1, s2, 'zzz'], 'a')
    assert resultado[0] is s1
    assert resultado[1] is s2


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual do código: propaga exceções)
# ---------------------------------------------------------------------------

def test_r1_substring_none_levanta_type_error_quando_ha_elementos():
    # 'x in None' ocorre dentro do laço, então só falha com elementos na lista
    with pytest.raises(TypeError):
        filter_by_substring(['abc'], None)


def test_r1_substring_none_com_lista_vazia_nao_levanta():
    # Sem elementos o laço não executa, nenhuma comparação é feita
    assert filter_by_substring([], None) == []


def test_r1_lista_none_levanta_type_error():
    with pytest.raises(TypeError):
        filter_by_substring(None, 'a')


def test_r1_elemento_nao_string_levanta_type_error():
    with pytest.raises(TypeError):
        filter_by_substring(['abc', 123], 'a')


def test_r1_substring_inteira_levanta_type_error():
    with pytest.raises(TypeError):
        filter_by_substring(['abc'], 1)
