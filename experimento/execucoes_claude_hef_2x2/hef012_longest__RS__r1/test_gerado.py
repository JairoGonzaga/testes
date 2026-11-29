import pytest
from alvo import longest


# R1 - Retorna a string mais longa da lista.
def test_r1_retorna_string_mais_longa_simples():
    assert longest(['a', 'bb', 'ccc']) == 'ccc'


def test_r1_retorna_string_mais_longa_mesmo_fora_do_inicio():
    assert longest(['a', 'bbbb', 'cc']) == 'bbbb'


def test_r1_retorna_string_mais_longa_no_final():
    assert longest(['x', 'yy', 'zzzz']) == 'zzzz'


# R1 - Em caso de empate, retorna a primeira ocorrência.
def test_r1_empate_retorna_primeira_ocorrencia():
    assert longest(['a', 'b', 'c']) == 'a'


def test_r1_empate_entre_duas_strings_longas_retorna_primeira():
    assert longest(['aa', 'bb', 'c']) == 'aa'


def test_r1_empate_no_maximo_com_strings_menores_no_meio():
    assert longest(['ab', 'x', 'cd', 'y']) == 'ab'


def test_r1_empate_maximo_nao_e_primeiro_elemento():
    assert longest(['a', 'bb', 'cc', 'd']) == 'bb'


# R1 - Lista vazia retorna None.
def test_r1_lista_vazia_retorna_none():
    assert longest([]) is None


# Valores-limite: lista com um único elemento.
def test_r1_lista_com_um_elemento_retorna_esse_elemento():
    assert longest(['abc']) == 'abc'


def test_r1_lista_com_um_elemento_vazio_retorna_string_vazia():
    assert longest(['']) == ''


# Valores-limite: strings vazias misturadas.
def test_r1_strings_vazias_e_nao_vazias_retorna_maior_nao_vazia():
    assert longest(['', 'a', '']) == 'a'


def test_r1_todas_strings_vazias_retorna_primeira_vazia():
    assert longest(['', '', '']) == ''


def test_r1_string_vazia_antes_de_nao_vazia_de_mesmo_tamanho_nao_aplica():
    # Tamanho 0 nunca é o máximo quando há uma string não vazia.
    assert longest(['', 'z']) == 'z'


# Valores-limite: comparação de comprimento (um a mais / um a menos).
def test_r1_diferenca_de_um_caractere_escolhe_a_maior():
    assert longest(['abcd', 'abcde']) == 'abcde'


def test_r1_diferenca_de_um_caractere_invertida_escolhe_a_maior():
    assert longest(['abcde', 'abcd']) == 'abcde'


def test_r1_mesmo_comprimento_diferente_conteudo_retorna_primeira():
    assert longest(['abc', 'xyz']) == 'abc'


# Caracteres especiais e unicode (comprimento em caracteres).
def test_r1_strings_com_espacos_e_simbolos():
    assert longest(['a b', 'c', '!!!!']) == '!!!!'


def test_r1_strings_unicode_contam_caracteres_e_nao_bytes():
    assert longest(['ção', 'ab']) == 'ção'


# Tipo de retorno: deve ser a própria string da lista (mesmo objeto/valor).
def test_r1_retorno_e_instancia_de_str():
    resultado = longest(['a', 'bb'])
    assert isinstance(resultado, str)
    assert resultado == 'bb'


def test_r1_retorno_none_nao_e_string_vazia():
    assert longest([]) is None
    assert longest([]) != ''


# Entradas com muitos elementos.
def test_r1_lista_longa_retorna_maior_com_primeira_ocorrencia_do_maximo():
    entrada = ['a' * i for i in range(1, 50)]
    assert longest(entrada) == 'a' * 49


def test_r1_lista_longa_com_maximo_repetido_retorna_primeira_ocorrencia():
    entrada = ['x', 'yyy', 'zz', 'www', 'v']
    assert longest(entrada) == 'yyy'


# Entrada inválida: o código não trata tipos incorretos explicitamente.
def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        longest(None)


def test_r1_elemento_nao_string_levanta_type_error():
    with pytest.raises(TypeError):
        longest([1, 2, 3])
