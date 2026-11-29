import pytest
from alvo import concatenate


# R1 — Concatena uma lista de strings em uma única string


def test_r1_lista_vazia_retorna_string_vazia():
    assert concatenate([]) == ''


def test_r1_exemplo_da_docstring_abc():
    assert concatenate(['a', 'b', 'c']) == 'abc'


def test_r1_uma_unica_string_retorna_a_propria_string():
    assert concatenate(['abc']) == 'abc'


def test_r1_uma_unica_string_vazia_retorna_string_vazia():
    assert concatenate(['']) == ''


def test_r1_varias_strings_vazias_retornam_string_vazia():
    assert concatenate(['', '', '']) == ''


def test_r1_strings_vazias_intercaladas_nao_alteram_resultado():
    assert concatenate(['a', '', 'b', '', 'c']) == 'abc'


def test_r1_ordem_das_strings_e_preservada():
    assert concatenate(['c', 'b', 'a']) == 'cba'


def test_r1_strings_com_multiplos_caracteres():
    assert concatenate(['ab', 'cd', 'ef']) == 'abcdef'


def test_r1_espacos_sao_preservados():
    assert concatenate(['a ', ' b', ' ']) == 'a  b '


def test_r1_quebras_de_linha_e_tabulacoes_sao_preservadas():
    assert concatenate(['a\n', '\tb']) == 'a\n\tb'


def test_r1_caracteres_unicode_sao_preservados():
    assert concatenate(['ção', 'ã', '😀']) == 'ção'+'ã'+'😀'


def test_r1_strings_com_repeticao():
    assert concatenate(['ab', 'ab', 'ab']) == 'ababab'


def test_r1_resultado_e_do_tipo_str():
    assert isinstance(concatenate(['a', 'b']), str)


def test_r1_lista_vazia_resultado_e_do_tipo_str():
    assert isinstance(concatenate([]), str)


def test_r1_nao_modifica_a_lista_de_entrada():
    entrada = ['a', 'b', 'c']
    concatenate(entrada)
    assert entrada == ['a', 'b', 'c']


def test_r1_lista_grande_de_strings():
    entrada = ['x'] * 10000
    assert concatenate(entrada) == 'x' * 10000


def test_r1_string_grande_unica():
    grande = 'y' * 100000
    assert concatenate([grande]) == grande


def test_r1_entrada_com_tupla_de_strings_funciona_via_join():
    # Comportamento atual: ''.join aceita qualquer iterável de str
    assert concatenate(('a', 'b', 'c')) == 'abc'


def test_r1_entrada_nao_lista_string_iterada_caractere_a_caractere():
    # Comportamento atual: ''.join sobre uma str itera seus caracteres
    assert concatenate('abc') == 'abc'


@pytest.mark.parametrize("entrada, esperado", [
    ([], ''),
    (['a'], 'a'),
    (['a', 'b'], 'ab'),
    (['a', 'b', 'c'], 'abc'),
    (['', 'a', ''], 'a'),
])
def test_r1_parametrizado_casos_limite(entrada, esperado):
    assert concatenate(entrada) == esperado


# R1 — Entradas inválidas (comportamento atual: lançam TypeError)


def test_r1_entrada_none_lanca_type_error():
    with pytest.raises(TypeError):
        concatenate(None)


def test_r1_elemento_nao_string_inteiro_lanca_type_error():
    with pytest.raises(TypeError):
        concatenate(['a', 1, 'b'])


def test_r1_elemento_none_lanca_type_error():
    with pytest.raises(TypeError):
        concatenate(['a', None])


def test_r1_elemento_bytes_lanca_type_error():
    with pytest.raises(TypeError):
        concatenate([b'a', b'b'])


def test_r1_elemento_lista_aninhada_lanca_type_error():
    with pytest.raises(TypeError):
        concatenate([['a'], ['b']])
