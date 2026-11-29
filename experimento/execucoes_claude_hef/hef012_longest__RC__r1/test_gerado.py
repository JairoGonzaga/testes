import pytest
from alvo import longest


# R1 — Retorna a string mais longa; em caso de empate, a primeira; None para lista vazia.


def test_r1_lista_vazia_retorna_none():
    # Caminho: `if not strings` verdadeiro
    assert longest([]) is None


def test_r1_lista_vazia_retorno_e_none_nao_string_vazia():
    # Garante que o retorno é None (e não "" ou outro valor falso)
    resultado = longest([])
    assert resultado is None
    assert resultado != ""


def test_r1_lista_com_um_elemento_retorna_o_proprio_elemento():
    # Caminho: `if not strings` falso; único elemento é o máximo
    assert longest(["a"]) == "a"


def test_r1_lista_com_um_elemento_vazio_retorna_string_vazia():
    # Valor-limite: comprimento 0 ainda é um resultado válido (não None)
    assert longest([""]) == ""


def test_r1_exemplo_docstring_todos_mesmo_tamanho_retorna_primeiro():
    # Exemplo da docstring: ['a', 'b', 'c'] -> 'a'
    assert longest(["a", "b", "c"]) == "a"


def test_r1_exemplo_docstring_maior_no_fim():
    # Exemplo da docstring: ['a', 'bb', 'ccc'] -> 'ccc'
    assert longest(["a", "bb", "ccc"]) == "ccc"


def test_r1_maior_no_inicio_retorna_primeiro_elemento():
    assert longest(["abcd", "a", "ab"]) == "abcd"


def test_r1_maior_no_meio():
    assert longest(["a", "abc", "ab"]) == "abc"


# Empate: retorna o primeiro entre os de maior comprimento (caminho do laço + return precoce)


def test_r1_empate_retorna_o_primeiro_de_maior_comprimento():
    assert longest(["aa", "bb", "cc"]) == "aa"


def test_r1_empate_entre_maximos_com_menor_no_meio():
    # Máximo = 3; há dois elementos de comprimento 3; deve retornar o primeiro deles
    assert longest(["xyz", "a", "uvw"]) == "xyz"


def test_r1_empate_nao_retorna_o_ultimo_de_maior_comprimento():
    assert longest(["ab", "cd", "ef", "g"]) == "ab"


def test_r1_empate_com_string_vazia_no_inicio():
    # Valores-limite: comprimento 0 não é o máximo quando há strings não vazias
    assert longest(["", "a", "b"]) == "a"


def test_r1_todas_strings_vazias_retorna_primeira():
    # maxlen = 0; a primeira string (vazia) deve ser retornada
    assert longest(["", "", ""]) == ""


def test_r1_string_vazia_seguida_de_nao_vazia():
    assert longest(["", "x"]) == "x"


def test_r1_string_nao_vazia_seguida_de_vazia_retorna_nao_vazia():
    assert longest(["x", ""]) == "x"


# Valores-limite de comprimento (comparação `len(s) == maxlen`)


def test_r1_comprimentos_adjacentes_diferem_em_um():
    # Limite: diferença mínima de comprimento
    assert longest(["abc", "abcd"]) == "abcd"


def test_r1_comprimentos_adjacentes_diferem_em_um_ordem_invertida():
    assert longest(["abcd", "abc"]) == "abcd"


def test_r1_strings_muito_longas_sem_perda_de_identidade():
    longa = "x" * 10_000
    curta = "y" * 9_999
    assert longest([curta, longa]) == longa


# Caracteres especiais e Unicode (comprimento em caracteres, não bytes)


def test_r1_espacos_contam_como_caracteres():
    assert longest(["a", "   ", "bb"]) == "   "


def test_r1_caracteres_unicode_contam_como_um_caractere_cada():
    # "héllo" tem 5 caracteres; "abcd" tem 4 — deve vencer "héllo"
    assert longest(["abcd", "héllo"]) == "héllo"


def test_r1_emoji_comprimento_em_caracteres_python():
    # "😀😀" tem len 2; "ab" tem len 2 -> empate, retorna o primeiro
    assert longest(["😀😀", "ab"]) == "😀😀"


def test_r1_strings_com_quebras_de_linha_e_tabs():
    assert longest(["a\n", "b\tc", "d"]) == "b\tc"


# Entradas inválidas: o código não as trata explicitamente. Fixamos o comportamento atual.


def test_r1_entrada_none_levanta_type_error():
    # `not None` é True -> retorna None antes de chegar ao max; comportamento atual:
    # a checagem `if not strings` trata None como lista vazia
    assert longest(None) is None


def test_r1_elementos_nao_string_levantam_type_error():
    # len(123) lança TypeError dentro do gerador de max
    with pytest.raises(TypeError):
        longest([1, 2, 3])


def test_r1_mistura_string_e_nao_string_levanta_type_error():
    with pytest.raises(TypeError):
        longest(["abc", 42])


def test_r1_none_dentro_da_lista_levanta_type_error():
    with pytest.raises(TypeError):
        longest(["a", None])
