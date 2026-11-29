import pytest
from alvo import filter_by_substring


# R1 — Filtra a lista mantendo apenas as strings que contêm a substring


def test_r1_docstring_lista_vazia():
    # Exemplo da docstring: lista vazia retorna lista vazia
    assert filter_by_substring([], 'a') == []


def test_r1_docstring_exemplo_principal():
    # Exemplo da docstring: mantém apenas as strings que contêm 'a'
    assert filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a') == ['abc', 'bacd', 'array']


def test_r1_nenhuma_string_contem_substring():
    assert filter_by_substring(['abc', 'bcd', 'cde'], 'z') == []


def test_r1_todas_strings_contem_substring():
    assert filter_by_substring(['abc', 'bac', 'cab'], 'a') == ['abc', 'bac', 'cab']


def test_r1_preserva_ordem_original():
    assert filter_by_substring(['zza', 'ab', 'a', 'ba'], 'a') == ['zza', 'ab', 'a', 'ba']


def test_r1_preserva_duplicatas():
    assert filter_by_substring(['a', 'b', 'a', 'ca'], 'a') == ['a', 'a', 'ca']


def test_r1_substring_vazia_retorna_todas_as_strings():
    # 'x in s' é True para qualquer s quando x == ''
    assert filter_by_substring(['abc', '', 'xyz'], '') == ['abc', '', 'xyz']


def test_r1_lista_vazia_com_substring_vazia():
    assert filter_by_substring([], '') == []


def test_r1_string_vazia_na_lista_sem_substring_vazia():
    # '' só contém a substring vazia
    assert filter_by_substring(['', 'a'], 'a') == ['a']


def test_r1_substring_igual_a_string_inteira():
    assert filter_by_substring(['abc', 'abd', 'ab'], 'abc') == ['abc']


def test_r1_substring_maior_que_strings():
    assert filter_by_substring(['a', 'ab'], 'abc') == []


def test_r1_correspondencia_sensivel_a_maiusculas():
    assert filter_by_substring(['Abc', 'abc', 'ABC'], 'a') == ['abc']


def test_r1_substring_no_inicio_meio_e_fim():
    assert filter_by_substring(['xab', 'axb', 'xba', 'ab'], 'ab') == ['xab', 'ab']


def test_r1_substring_com_espacos_e_caracteres_especiais():
    assert filter_by_substring(['a b', 'a-b', 'ab'], ' ') == ['a b']
    assert filter_by_substring(['a.b', 'ab'], '.') == ['a.b']


def test_r1_substring_multibyte_unicode():
    assert filter_by_substring(['café', 'cafe', 'ação'], 'é') == ['café']


def test_r1_nao_modifica_lista_de_entrada():
    entrada = ['abc', 'cde', 'bac']
    copia = list(entrada)
    filter_by_substring(entrada, 'a')
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = ['abc', 'bcd']
    resultado = filter_by_substring(entrada, 'a')
    assert resultado is not entrada
    assert isinstance(resultado, list)


def test_r1_resultado_e_lista_mesmo_sem_correspondencias():
    resultado = filter_by_substring(['abc'], 'z')
    assert resultado == []
    assert isinstance(resultado, list)


def test_r1_retorna_os_mesmos_objetos_string():
    entrada = ['abc', 'bac']
    resultado = filter_by_substring(entrada, 'a')
    assert resultado[0] is entrada[0]
    assert resultado[1] is entrada[1]


def test_r1_substring_nao_contigua_nao_corresponde():
    # 'ac' não é substring de 'abc'
    assert filter_by_substring(['abc'], 'ac') == []


# Entradas inválidas: o código não as trata explicitamente; o comportamento
# atual decorre do operador 'in' e da iteração sobre a lista.


def test_r1_entrada_invalida_substring_none_levanta_typeerror():
    with pytest.raises(TypeError):
        filter_by_substring(['abc'], None)


def test_r1_entrada_invalida_lista_none_levanta_typeerror():
    with pytest.raises(TypeError):
        filter_by_substring(None, 'a')


def test_r1_elemento_nao_string_levanta_typeerror():
    # 'a' in 1 não é suportado pelo operador 'in'
    with pytest.raises(TypeError):
        filter_by_substring([1, 'a'], 'a')


def test_r1_substring_inteira_levanta_typeerror():
    with pytest.raises(TypeError):
        filter_by_substring(['abc'], 1)
