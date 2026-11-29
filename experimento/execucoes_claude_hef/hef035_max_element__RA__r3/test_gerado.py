import pytest

from alvo import max_element


# R1 — Retorna o maior elemento da lista.


def test_r1_exemplo_docstring_simples():
    # Exemplo 1 da docstring
    assert max_element([1, 2, 3]) == 3


def test_r1_exemplo_docstring_com_negativos_e_repeticoes():
    # Exemplo 2 da docstring
    assert max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == 123


def test_r1_lista_com_um_elemento():
    # Caminho: laço executa uma vez; nenhuma comparação verdadeira
    assert max_element([7]) == 7


def test_r1_maximo_no_primeiro_elemento():
    # Caminho: if e > m nunca verdadeiro após a inicialização
    assert max_element([10, 1, 2, 3]) == 10


def test_r1_maximo_no_ultimo_elemento():
    # Caminho: if verdadeiro na última iteração
    assert max_element([1, 2, 3, 10]) == 10


def test_r1_maximo_no_meio():
    assert max_element([1, 9, 3, 4]) == 9


def test_r1_todos_iguais():
    # Caminho: comparação e > m sempre falsa (igualdade não atualiza)
    assert max_element([4, 4, 4, 4]) == 4


def test_r1_todos_negativos():
    assert max_element([-5, -1, -10, -3]) == -1


def test_r1_negativo_unico():
    assert max_element([-42]) == -42


def test_r1_zero_como_maximo():
    assert max_element([-3, -2, 0, -1]) == 0


def test_r1_valores_limite_comparacao_estrita():
    # Valor igual ao máximo atual não substitui, mas o resultado é o mesmo valor
    assert max_element([3, 3.0]) == 3


def test_r1_comparacao_com_floats():
    assert max_element([0.5, 0.25, 1.75, 1.5]) == 1.75


def test_r1_floats_negativos_e_positivos():
    assert max_element([-0.5, 2.5, -1.0]) == 2.5


def test_r1_ordem_decrescente():
    assert max_element([9, 7, 5, 3, 1]) == 9


def test_r1_ordem_crescente():
    assert max_element([1, 3, 5, 7, 9]) == 9


def test_r1_inteiros_grandes():
    assert max_element([10**12, 10**6, 10**9]) == 10**12


def test_r1_tupla_de_valores_numericos_mesmo_com_tipo_list_na_assinatura():
    # A função apenas itera; com sequências indexáveis e iteráveis, o resultado é o mesmo
    assert max_element((2, 8, 4)) == 8


def test_r1_lista_de_strings_usa_ordem_lexicografica():
    # Comportamento atual: compara com '>' sem restrição de tipo
    assert max_element(["apple", "banana", "cherry"]) == "cherry"


# R1 — Entradas inválidas (comportamento atual do código)


def test_r1_lista_vazia_levanta_index_error():
    # m = l[0] falha em lista vazia; o código atual não trata esse caso
    with pytest.raises(IndexError):
        max_element([])


def test_r1_tipos_incomparaveis_levantam_type_error():
    # Comparar int com str lança TypeError em Python 3
    with pytest.raises(TypeError):
        max_element([1, "2", 3])


def test_r1_none_na_lista_levanta_type_error():
    with pytest.raises(TypeError):
        max_element([1, None, 3])
