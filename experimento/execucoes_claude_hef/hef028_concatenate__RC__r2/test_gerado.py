"""Testes de regressão para concatenate.

Fixam o comportamento atual (em produção) de concatenate:
- R1: concatena uma lista de strings em uma única string, usando ''.join.
"""
import pytest
from alvo import concatenate


# R1 — lista vazia retorna string vazia
def test_r1_lista_vazia_retorna_string_vazia():
    assert concatenate([]) == ''


# R1 — exemplo da docstring
def test_r1_exemplo_docstring_abc():
    assert concatenate(['a', 'b', 'c']) == 'abc'


# R1 — um único elemento retorna o próprio elemento
def test_r1_um_elemento_retorna_o_proprio_elemento():
    assert concatenate(['x']) == 'x'


# R1 — um único elemento vazio retorna string vazia
def test_r1_um_elemento_vazio_retorna_string_vazia():
    assert concatenate(['']) == ''


# R1 — múltiplos elementos vazios resultam em string vazia
def test_r1_multiplos_elementos_vazios_resultam_em_string_vazia():
    assert concatenate(['', '', '']) == ''


# R1 — elementos vazios intercalados não alteram o resultado
def test_r1_elementos_vazios_intercalados_sao_ignorados_na_juncao():
    assert concatenate(['a', '', 'b', '', 'c']) == 'abc'


# R1 — a ordem dos elementos é preservada
def test_r1_preserva_ordem_dos_elementos():
    assert concatenate(['c', 'b', 'a']) == 'cba'


# R1 — strings multicaractere são concatenadas integralmente
def test_r1_strings_multicaractere_concatenadas_integralmente():
    assert concatenate(['ab', 'cd', 'ef']) == 'abcdef'


# R1 — não há separador inserido entre os elementos
def test_r1_nao_insere_separador_entre_elementos():
    assert concatenate(['a', 'b']) == 'ab'
    assert 'a b' not in concatenate(['a', 'b'])


# R1 — espaços são tratados como caracteres comuns
def test_r1_espacos_sao_preservados():
    assert concatenate(['a ', ' b']) == 'a  b'


# R1 — caracteres especiais e quebras de linha são preservados
def test_r1_caracteres_especiais_e_quebras_de_linha_preservados():
    assert concatenate(['a\n', '\tb', '!@#']) == 'a\n\tb!@#'


# R1 — caracteres Unicode são preservados
def test_r1_unicode_preservado():
    assert concatenate(['olá', ' ', 'mundo']) == 'olá mundo'


# R1 — elementos repetidos são concatenados repetidamente
def test_r1_elementos_repetidos_concatenados_repetidamente():
    assert concatenate(['ab', 'ab', 'ab']) == 'ababab'


# R1 — grande quantidade de elementos
def test_r1_lista_grande_concatenada_corretamente():
    entrada = ['x'] * 1000
    assert concatenate(entrada) == 'x' * 1000


# R1 — o resultado é do tipo str
def test_r1_retorno_e_do_tipo_str():
    assert isinstance(concatenate(['a', 'b']), str)
    assert isinstance(concatenate([]), str)


# R1 — a lista de entrada não é modificada
def test_r1_nao_modifica_lista_de_entrada():
    entrada = ['a', 'b', 'c']
    copia = list(entrada)
    concatenate(entrada)
    assert entrada == copia


# R1 — entradas inválidas: elementos não-string geram TypeError (comportamento de str.join)
@pytest.mark.parametrize("entrada", [
    [1, 2, 3],
    ['a', 1],
    [None],
    ['a', None, 'b'],
])
def test_r1_elementos_nao_string_levantam_type_error(entrada):
    with pytest.raises(TypeError):
        concatenate(entrada)


# R1 — entrada que não é lista/iterável de strings: None levanta TypeError
def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        concatenate(None)


# R1 — uma string pura é iterada caractere a caractere e concatenada de volta
def test_r1_string_pura_como_entrada_retorna_a_mesma_string():
    assert concatenate('abc') == 'abc'


# R1 — tupla funciona como iterável de entrada
def test_r1_tupla_como_entrada_concatenada():
    assert concatenate(('a', 'b', 'c')) == 'abc'
