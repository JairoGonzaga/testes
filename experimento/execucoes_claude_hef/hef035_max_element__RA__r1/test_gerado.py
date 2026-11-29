import pytest

from alvo import max_element


# R1 — Retorna o maior elemento da lista.


def test_r1_exemplo_docstring_lista_simples():
    # Exemplo 1 da docstring
    assert max_element([1, 2, 3]) == 3


def test_r1_exemplo_docstring_lista_com_negativos_e_repeticoes():
    # Exemplo 2 da docstring
    assert max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == 123


def test_r1_elemento_unico():
    # Único elemento: o laço nunca entra no if com comparação verdadeira
    assert max_element([42]) == 42


def test_r1_elemento_unico_negativo():
    assert max_element([-7]) == -7


def test_r1_elemento_unico_zero():
    assert max_element([0]) == 0


# Caminho: primeiro elemento é o máximo (if nunca verdadeiro após inicialização)


def test_r1_primeiro_elemento_e_o_maximo():
    assert max_element([10, 1, 2, 3, 4]) == 10


def test_r1_primeiro_elemento_maximo_com_negativos():
    assert max_element([-1, -2, -3]) == -1


# Caminho: último elemento é o máximo (if verdadeiro na última iteração)


def test_r1_ultimo_elemento_e_o_maximo():
    assert max_element([1, 2, 3, 4, 10]) == 10


def test_r1_ultimo_elemento_maximo_com_negativos():
    assert max_element([-10, -20, -5]) == -5


# Caminho: máximo no meio da lista


def test_r1_maximo_no_meio():
    assert max_element([1, 9, 3]) == 9


def test_r1_maximo_no_meio_com_negativos():
    assert max_element([-5, -1, -3]) == -1


# Valores-limite da comparação `e > m` (estritamente maior)


def test_r1_elementos_iguais_retorna_o_valor():
    # Todos iguais: comparação `e > m` sempre falsa, retorna o valor inicial
    assert max_element([4, 4, 4, 4]) == 4


def test_r1_empate_no_maximo_retorna_valor_comum():
    assert max_element([3, 7, 7, 2]) == 7


def test_r1_empate_primeiro_e_ultimo_maximos():
    assert max_element([8, 1, 8]) == 8


def test_r1_diferenca_minima_no_fim():
    # Menor diferença possível: 1 acima do anterior, na última posição
    assert max_element([5, 4, 5, 6]) == 6


def test_r1_diferenca_minima_no_inicio():
    assert max_element([6, 5, 6]) == 6


# Valores-limite numéricos


def test_r1_zero_como_maximo_com_negativos():
    assert max_element([-3, -2, 0, -1]) == 0


def test_r1_todos_negativos():
    assert max_element([-100, -50, -75, -51]) == -50


def test_r1_mistura_de_sinais():
    assert max_element([-1, 0, 1]) == 1


def test_r1_inteiros_grandes():
    assert max_element([10**12, 10**6, 10**15, 10**9]) == 10**15


def test_r1_floats():
    assert max_element([1.5, 2.25, -0.5, 2.0]) == 2.25


def test_r1_floats_e_inteiros_misturados():
    assert max_element([1, 2.5, 2]) == 2.5


def test_r1_inteiro_e_float_iguais_retorna_primeiro():
    # 3 e 3.0 são iguais; `3.0 > 3` é falso, então retorna o primeiro (int 3)
    result = max_element([3, 3.0])
    assert result == 3
    assert type(result) is int


def test_r1_float_igual_primeiro_retorna_float():
    result = max_element([3.0, 3])
    assert result == 3.0
    assert type(result) is float


def test_r1_booleanos_tratados_como_inteiros():
    # True == 1 e False == 0 em comparações Python
    assert max_element([False, True, False]) is True


def test_r1_strings_comparadas_lexicograficamente():
    assert max_element(["apple", "banana", "cherry"]) == "cherry"


def test_r1_strings_com_prefixo():
    assert max_element(["a", "ab", "aa"]) == "ab"


# Entradas inválidas / casos de borda


def test_r1_lista_vazia_levanta_indexerror():
    # O código acessa l[0] sem verificar tamanho
    with pytest.raises(IndexError):
        max_element([])


def test_r1_tipos_incomparaveis_levantam_typeerror():
    # Comparação entre str e int não é suportada
    with pytest.raises(TypeError):
        max_element([1, "a", 2])


def test_r1_none_na_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        max_element([1, None, 2])


def test_r1_entrada_nao_lista_string_iteravel():
    # String é indexável e iterável: retorna o maior caractere pelo código
    assert max_element("abc") == "c"


def test_r1_entrada_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        max_element(5)


def test_r1_tupla_funciona_como_sequencia():
    assert max_element((2, 9, 4)) == 9


def test_r1_nao_modifica_a_lista_original():
    entrada = [3, 1, 4, 1, 5]
    copia = list(entrada)
    max_element(entrada)
    assert entrada == copia


def test_r1_lista_grande():
    entrada = list(range(10000))
    assert max_element(entrada) == 9999


def test_r1_lista_grande_maximo_no_meio():
    entrada = list(range(5000)) + [10**6] + list(range(5000))
    assert max_element(entrada) == 10**6
