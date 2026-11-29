import pytest
from typing import List

from alvo import concatenate


# R1 — Concatenar uma lista de strings em uma única string

def test_r1_lista_vazia_retorna_string_vazia():
    assert concatenate([]) == ''


def test_r1_exemplo_da_docstring_abc():
    assert concatenate(['a', 'b', 'c']) == 'abc'


def test_r1_lista_com_um_elemento_retorna_o_proprio_elemento():
    assert concatenate(['abc']) == 'abc'


def test_r1_lista_com_um_elemento_vazio():
    assert concatenate(['']) == ''


def test_r1_multiplos_elementos_vazios_resultam_em_string_vazia():
    assert concatenate(['', '', '']) == ''


def test_r1_elementos_vazios_intercalados_nao_adicionam_separador():
    assert concatenate(['a', '', 'b', '', 'c']) == 'abc'


def test_r1_elementos_vazios_nas_extremidades():
    assert concatenate(['', 'abc', '']) == 'abc'


def test_r1_sem_separador_entre_elementos():
    assert concatenate(['ab', 'cd']) == 'abcd'


def test_r1_preserva_ordem_dos_elementos():
    assert concatenate(['c', 'b', 'a']) == 'cba'


def test_r1_preserva_espacos_em_branco():
    assert concatenate([' ', 'a ', ' b']) == ' a  b'


def test_r1_preserva_quebras_de_linha_e_tabs():
    assert concatenate(['a\n', '\tb']) == 'a\n\tb'


def test_r1_preserva_caixa_das_letras():
    assert concatenate(['Ab', 'cD']) == 'AbcD'


def test_r1_preserva_caracteres_unicode():
    assert concatenate(['á', 'é', '漢', '😀']) == 'áé漢😀'


def test_r1_strings_com_caracteres_especiais():
    assert concatenate(['a,b', ';', '"x"', "'y'"]) == 'a,b;"x"\'y\''


def test_r1_muitos_elementos():
    entrada = [str(i) for i in range(1000)]
    esperado = ''.join(str(i) for i in range(1000))
    assert concatenate(entrada) == esperado


def test_r1_string_longa_unica():
    texto = 'x' * 10000
    assert concatenate([texto]) == texto


def test_r1_resultado_e_do_tipo_str():
    resultado = concatenate(['a', 'b'])
    assert isinstance(resultado, str)


def test_r1_resultado_da_lista_vazia_e_do_tipo_str():
    assert isinstance(concatenate([]), str)


def test_r1_nao_modifica_lista_de_entrada():
    entrada: List[str] = ['a', 'b', 'c']
    copia = list(entrada)
    concatenate(entrada)
    assert entrada == copia


def test_r1_entrada_tupla_funciona_pois_join_aceita_iteraveis():
    assert concatenate(('a', 'b', 'c')) == 'abc'


def test_r1_entrada_com_elementos_nao_string_levanta_typeerror():
    with pytest.raises(TypeError):
        concatenate(['a', 1, 'b'])


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        concatenate(None)


def test_r1_entrada_string_iteravel_concatena_caracteres():
    assert concatenate('abc') == 'abc'
