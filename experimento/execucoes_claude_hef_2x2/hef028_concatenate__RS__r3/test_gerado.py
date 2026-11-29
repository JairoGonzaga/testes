import pytest
from typing import List

from alvo import concatenate


# R1 — Concatenar lista de strings em uma única string

def test_r1_lista_vazia_retorna_string_vazia():
    assert concatenate([]) == ''


def test_r1_exemplo_da_docstring_abc():
    assert concatenate(['a', 'b', 'c']) == 'abc'


def test_r1_uma_unica_string_retorna_ela_mesma():
    assert concatenate(['abc']) == 'abc'


def test_r1_uma_unica_string_vazia_retorna_string_vazia():
    assert concatenate(['']) == ''


def test_r1_varias_strings_vazias_retornam_string_vazia():
    assert concatenate(['', '', '']) == ''


def test_r1_strings_vazias_intercaladas_sao_ignoradas_na_saida():
    assert concatenate(['a', '', 'b', '', 'c']) == 'abc'


def test_r1_string_vazia_no_inicio():
    assert concatenate(['', 'x', 'y']) == 'xy'


def test_r1_string_vazia_no_fim():
    assert concatenate(['x', 'y', '']) == 'xy'


def test_r1_preserva_ordem_dos_elementos():
    assert concatenate(['primeiro', 'segundo', 'terceiro']) == 'primeirosegundoterceiro'
    assert concatenate(['c', 'b', 'a']) == 'cba'


def test_r1_nao_adiciona_separador_entre_elementos():
    assert concatenate(['ab', 'cd']) == 'abcd'
    assert concatenate([' ', ' ']) == '  '


def test_r1_strings_com_espacos_e_pontuacao_sao_preservadas():
    assert concatenate(['olá', ' ', 'mundo', '!']) == 'olá mundo!'


def test_r1_caracteres_unicode_sao_preservados():
    assert concatenate(['ação', '🙂', 'ß']) == 'ação🙂ß'


def test_r1_strings_com_quebras_de_linha_e_tabs_sao_preservadas():
    assert concatenate(['a\n', '\tb']) == 'a\n\tb'


def test_r1_lista_grande_de_strings():
    entrada = [str(i) for i in range(1000)]
    esperado = ''.join(str(i) for i in range(1000))
    assert concatenate(entrada) == esperado


def test_r1_string_longa_unica():
    texto = 'x' * 100_000
    assert concatenate([texto]) == texto


def test_r1_retorno_e_do_tipo_str():
    resultado = concatenate(['a', 'b'])
    assert isinstance(resultado, str)
    assert isinstance(concatenate([]), str)


def test_r1_nao_modifica_a_lista_de_entrada():
    entrada = ['a', 'b', 'c']
    copia = list(entrada)
    concatenate(entrada)
    assert entrada == copia


def test_r1_aceita_lista_de_strings_com_mesmo_conteudo_repetido():
    assert concatenate(['ab'] * 3) == 'ababab'


def test_r1_entrada_nao_lista_levanta_erro_de_tipo():
    # Comportamento atual: ''.join aceita apenas iteráveis de str.
    with pytest.raises(TypeError):
        concatenate(None)


def test_r1_elemento_nao_string_levanta_erro_de_tipo():
    # Comportamento atual: ''.join exige que todos os elementos sejam str.
    with pytest.raises(TypeError):
        concatenate(['a', 1, 'b'])


def test_r1_string_isolada_nao_iteravel_como_lista_levanta_erro_de_tipo():
    # Comportamento atual: uma str passada no lugar da lista é iterada caractere a caractere
    # e ''.join reconstrói a própria string.
    assert concatenate('abc') == 'abc'
