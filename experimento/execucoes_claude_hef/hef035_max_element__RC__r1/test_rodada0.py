import pytest

from alvo import max_element


# R1 — Retorna o maior elemento da lista.


def test_r1_exemplo_docstring_simples():
    # Exemplo 1 da docstring
    assert max_element([1, 2, 3]) == 3


def test_r1_exemplo_docstring_com_negativos():
    # Exemplo 2 da docstring
    assert max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == 123


def test_r1_lista_com_um_elemento():
    # Caso mínimo: o laço executa uma vez e nenhuma comparação verdadeira ocorre
    assert max_element([7]) == 7


def test_r1_lista_com_um_elemento_negativo():
    assert max_element([-7]) == -7


def test_r1_maximo_no_inicio():
    # O primeiro elemento é o máximo: o if nunca é verdadeiro
    assert max_element([10, 1, 2, 3]) == 10


def test_r1_maximo_no_fim():
    # O último elemento é o máximo: o if é verdadeiro somente na última iteração
    assert max_element([1, 2, 3, 10]) == 10


def test_r1_maximo_no_meio():
    assert max_element([1, 10, 3]) == 10


def test_r1_todos_iguais():
    # Comparação estrita (>): valores iguais não substituem m; resultado é o mesmo valor
    assert max_element([4, 4, 4, 4]) == 4


def test_r1_elementos_repetidos_do_maximo():
    assert max_element([3, 9, 9, 2, 9]) == 9


def test_r1_todos_negativos():
    # m inicial é negativo e deve ser substituído por valores menos negativos
    assert max_element([-5, -3, -10, -1, -7]) == -1


def test_r1_negativo_inicial_com_positivo_depois():
    assert max_element([-5, 0]) == 0


def test_r1_zero_como_maximo():
    assert max_element([-3, -2, 0, -1]) == 0


def test_r1_maximo_positivo_com_negativos_ao_redor():
    assert max_element([-100, 50, -200, 49, 0]) == 50


def test_r1_valores_grandes():
    assert max_element([10**12, 10**6, 10**15, -10**18]) == 10**15


def test_r1_valores_float():
    assert max_element([1.5, 2.25, -0.5, 2.0]) == 2.25


def test_r1_mistura_int_e_float():
    assert max_element([1, 2.5, 2]) == 2.5


def test_r1_ordem_crescente():
    assert max_element([1, 2, 3, 4, 5]) == 5


def test_r1_ordem_decrescente():
    assert max_element([5, 4, 3, 2, 1]) == 5


def test_r1_comparacao_estrita_retorna_primeira_ocorrencia_do_maximo():
    # Os valores são indistinguíveis por igualdade, mas o tipo do primeiro
    # máximo é preservado (int 3, não float 3.0), pois só há substituição com >
    resultado = max_element([3, 3.0, 2])
    assert resultado == 3
    assert isinstance(resultado, int)


def test_r1_tipo_de_retorno_preservado_str():
    # O código usa apenas > ; para strings a comparação é lexicográfica
    assert max_element(["apple", "banana", "cherry"]) == "cherry"


def test_r1_strings_lexicograficas_com_maiusculas():
    # 'Z' (90) < 'a' (97) na ordem de código, então 'a' vence
    assert max_element(["Z", "a"]) == "a"


# Caminhos de erro / entradas inválidas (comportamento atual)


def test_r1_lista_vazia_levanta_indexerror():
    # m = l[0] falha antes do laço; comportamento atual é IndexError
    with pytest.raises(IndexError):
        max_element([])


def test_r1_tipos_incomparaveis_levanta_typeerror():
    # Misturar tipos sem ordem definida levanta TypeError na comparação
    with pytest.raises(TypeError):
        max_element([1, "2", 3])


def test_r1_none_na_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        max_element([1, None, 3])


def test_r1_entrada_nao_iteravel_levanta_typeerror():
    # Inteiro não suporta indexação l[0]
    with pytest.raises(TypeError):
        max_element(5)
