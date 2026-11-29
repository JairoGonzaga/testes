import pytest
from typing import List

from alvo import concatenate


# R1 — Concatenar lista de strings em uma única string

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


def test_r1_string_vazia_no_inicio_e_no_fim():
    assert concatenate(['', 'ab', '']) == 'ab'


def test_r1_preserva_ordem_dos_elementos():
    assert concatenate(['c', 'a', 'b']) == 'cab'


def test_r1_preserva_ordem_inversa():
    assert concatenate(['z', 'y', 'x']) == 'zyx'


def test_r1_strings_multicaracteres():
    assert concatenate(['foo', 'bar', 'baz']) == 'foobarbaz'


def test_r1_preserva_espacos_em_branco():
    assert concatenate(['a ', ' b', '\t', '\n']) == 'a  b\t\n'


def test_r1_preserva_caracteres_maiusculos_e_minusculos():
    assert concatenate(['Ab', 'CD', 'eF']) == 'AbCDeF'


def test_r1_preserva_caracteres_unicode():
    assert concatenate(['ção', 'é', '日本']) == 'çãoé日本'


def test_r1_preserva_digitos_e_simbolos():
    assert concatenate(['1', '2!', '#3']) == '12!#3'


def test_r1_nao_adiciona_separador_entre_elementos():
    assert concatenate(['ab', 'cd']) == 'abcd'
    assert concatenate(['ab', 'cd']) != 'ab cd'


def test_r1_muitos_elementos():
    entrada = [str(i) for i in range(1000)]
    esperado = ''.join(str(i) for i in range(1000))
    assert concatenate(entrada) == esperado


def test_r1_nao_modifica_lista_de_entrada():
    entrada = ['a', 'b', 'c']
    concatenate(entrada)
    assert entrada == ['a', 'b', 'c']


def test_r1_retorna_tipo_str():
    resultado = concatenate(['a', 'b'])
    assert isinstance(resultado, str)


def test_r1_retorna_tipo_str_para_lista_vazia():
    assert isinstance(concatenate([]), str)


def test_r1_lista_com_elemento_nao_string_levanta_typeerror():
    with pytest.raises(TypeError):
        concatenate(['a', 1, 'c'])


def test_r1_lista_com_none_levanta_typeerror():
    with pytest.raises(TypeError):
        concatenate(['a', None])


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        concatenate(None)
