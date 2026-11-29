import pytest
from typing import List, Optional

from alvo import longest


# ---------------------------------------------------------------------------
# R1 — Retorna a string mais longa; em caso de empate, a primeira; None se vazia.
# ---------------------------------------------------------------------------

# Caminho: lista vazia (if not strings -> True) -> retorna None
def test_r1_lista_vazia_retorna_none():
    assert longest([]) is None


def test_r1_lista_vazia_retorna_none_do_tipo_none():
    resultado = longest([])
    assert resultado is None
    assert not isinstance(resultado, str)


# Caminho: lista com um único elemento (max de um item; primeiro e único match)
def test_r1_um_elemento_retorna_o_proprio_elemento():
    assert longest(['a']) == 'a'


def test_r1_um_elemento_vazio_retorna_string_vazia():
    # Fixa o comportamento atual: string vazia é um elemento válido (não é "falsy" tratado como vazio)
    assert longest(['']) == ''


# Exemplo da docstring: todos com o mesmo comprimento -> primeiro
def test_r1_exemplo_docstring_todos_iguais_retorna_primeiro():
    assert longest(['a', 'b', 'c']) == 'a'


# Exemplo da docstring: uma string claramente mais longa
def test_r1_exemplo_docstring_mais_longa_no_fim():
    assert longest(['a', 'bb', 'ccc']) == 'ccc'


# Caminho: empate no máximo -> retorna a primeira ocorrência (if len(s) == maxlen)
def test_r1_empate_retorna_primeiro_entre_dois_maiores():
    assert longest(['aa', 'bb']) == 'aa'


def test_r1_empate_retorna_primeiro_quando_maior_esta_no_meio():
    assert longest(['a', 'bbb', 'ccc', 'd']) == 'bbb'


def test_r1_empate_nao_retorna_ultimo_maior():
    assert longest(['xyz', 'a', 'uvw']) == 'xyz'


# Caminho: maior string no início (primeiro match já é o máximo)
def test_r1_maior_no_inicio_retorna_primeiro():
    assert longest(['abcd', 'a', 'ab']) == 'abcd'


# Caminho: maior string no meio
def test_r1_maior_no_meio_retorna_essa_string():
    assert longest(['a', 'abc', 'ab']) == 'abc'


# Caminho: maior string no final
def test_r1_maior_no_final_retorna_essa_string():
    assert longest(['a', 'ab', 'abc']) == 'abc'


# Valores-limite de comprimento: diferença de exatamente 1 caractere
def test_r1_diferenca_de_um_caractere_escolhe_o_maior():
    assert longest(['abc', 'abcd']) == 'abcd'


def test_r1_diferenca_de_um_caractere_maior_primeiro():
    assert longest(['abcd', 'abc']) == 'abcd'


# Strings com comprimento 0 e 1 misturadas
def test_r1_strings_vazias_e_nao_vazias_escolhe_a_maior():
    assert longest(['', 'a', '']) == 'a'


def test_r1_apenas_strings_vazias_retorna_primeira_vazia():
    assert longest(['', '', '']) == ''


# Lista com muitos elementos de mesmo comprimento máximo
def test_r1_muitos_empates_retorna_primeiro():
    entrada = ['zz', 'yy', 'xx', 'ww']
    assert longest(entrada) == 'zz'


# Diferenciação de maiúsculas/minúsculas e caracteres não alfabéticos contam como caracteres
def test_r1_comprimento_considera_todos_os_caracteres():
    assert longest(['A', 'bb', '123']) == '123'


def test_r1_espacos_contam_para_comprimento():
    assert longest(['ab', 'a  ']) == 'a  '


# Unicode: comprimento medido em pontos de código (len), não em bytes
def test_r1_unicode_comprimento_por_caractere():
    assert longest(['áé', 'abc']) == 'abc'


def test_r1_unicode_empate_retorna_primeiro():
    assert longest(['áé', 'ab']) == 'áé'


# Entrada que não é lista de strings: fixa o comportamento atual (sem validação explícita)
def test_r1_entrada_tupla_funciona_como_iteravel():
    assert longest(('a', 'bb', 'ccc')) == 'ccc'


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        longest(None)


def test_r1_elemento_nao_string_levanta_type_error():
    # len() em inteiro levanta TypeError dentro do max(...)
    with pytest.raises(TypeError):
        longest(['a', 1, 'bb'])


def test_r1_nao_modifica_a_lista_de_entrada():
    entrada = ['a', 'bb', 'ccc']
    copia = list(entrada)
    longest(entrada)
    assert entrada == copia


def test_r1_retorna_o_mesmo_objeto_da_lista():
    s = 'ccc'
    entrada = ['a', 'bb', s]
    assert longest(entrada) is s
