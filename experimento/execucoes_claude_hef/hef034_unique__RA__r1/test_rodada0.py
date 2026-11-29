import pytest

from alvo import unique


# R1 — Retorna os elementos únicos de uma lista, em ordem crescente.


def test_r1_exemplo_da_docstring():
    assert unique([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [0, 2, 3, 5, 9, 123]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert unique([]) == []


def test_r1_elemento_unico_retorna_lista_com_ele_mesmo():
    assert unique([7]) == [7]


def test_r1_todos_iguais_retorna_um_unico_elemento():
    assert unique([4, 4, 4, 4]) == [4]


def test_r1_sem_duplicatas_apenas_ordena():
    assert unique([3, 1, 2]) == [1, 2, 3]


def test_r1_ja_ordenada_sem_duplicatas_permanece_igual():
    assert unique([1, 2, 3]) == [1, 2, 3]


def test_r1_ordem_decrescente_vira_crescente():
    assert unique([9, 7, 5, 3, 1]) == [1, 3, 5, 7, 9]


def test_r1_resultado_e_sempre_crescente():
    resultado = unique([10, 2, 8, 2, 10, 5])
    assert resultado == sorted(resultado)


def test_r1_resultado_nao_contem_duplicatas():
    resultado = unique([1, 1, 2, 2, 3, 3, 3])
    assert len(resultado) == len(set(resultado))


def test_r1_retorna_do_tipo_list():
    assert isinstance(unique([2, 1, 2]), list)


def test_r1_retorno_nao_e_a_mesma_instancia_da_entrada():
    entrada = [3, 1, 2]
    resultado = unique(entrada)
    assert resultado is not entrada


def test_r1_entrada_original_nao_e_modificada():
    entrada = [5, 3, 5, 2, 3, 3, 9, 0, 123]
    copia = list(entrada)
    unique(entrada)
    assert entrada == copia


# Valores-limite de inteiros: zero, negativos e positivos.


def test_r1_inteiro_zero_e_tratado_como_valor_valido():
    assert unique([0, 0, 1]) == [0, 1]


def test_r1_inteiros_negativos_sao_ordenados_corretamente():
    assert unique([-1, -5, -1, 0, 3, -5]) == [-5, -1, 0, 3]


def test_r1_apenas_negativos():
    assert unique([-3, -1, -3, -2]) == [-3, -2, -1]


def test_r1_inteiros_grandes():
    assert unique([10**18, 10**18, 1]) == [1, 10**18]


# Valores-limite de tipos numéricos mistos: igualdade entre int e float.


def test_r1_int_e_float_iguais_sao_deduplicados():
    resultado = unique([1, 1.0, 2])
    assert len(resultado) == 2
    assert resultado[0] == 1
    assert resultado[1] == 2


def test_r1_float_fracionario_e_mantido():
    assert unique([0.5, 0.25, 0.5]) == [0.25, 0.5]


def test_r1_zero_inteiro_e_zero_float_sao_iguais():
    resultado = unique([0, 0.0, -0.0])
    assert len(resultado) == 1


# Valores-limite de strings.


def test_r1_strings_sao_ordenadas_lexicograficamente():
    assert unique(["banana", "apple", "banana", "cherry"]) == [
        "apple",
        "banana",
        "cherry",
    ]


def test_r1_string_vazia_e_um_elemento_valido():
    assert unique(["", "a", ""]) == ["", "a"]


def test_r1_diferenca_de_maiusculas_gera_elementos_distintos():
    assert unique(["a", "A", "a"]) == ["A", "a"]


# Entradas com tipos mistos: a ordenação entre tipos incompatíveis falha.


def test_r1_tipos_mistos_incomparaveis_levantam_type_error():
    with pytest.raises(TypeError):
        unique([1, "a"])


# Entradas inválidas: o código não valida o tipo de entrada.


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        unique(None)


def test_r1_inteiro_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        unique(42)


def test_r1_elementos_nao_hasheaveis_levantam_type_error():
    with pytest.raises(TypeError):
        unique([[1, 2], [1, 2]])


def test_r1_dicionario_e_iterado_pelas_chaves():
    assert unique({"b": 1, "a": 2, "b": 3}) == ["a", "b"]


def test_r1_tupla_de_entrada_e_aceita_e_retorna_lista():
    assert unique((3, 1, 3)) == [1, 3]


def test_r1_conjunto_de_entrada_e_aceito():
    assert unique({4, 2, 4}) == [2, 4]


def test_r1_string_como_entrada_retorna_caracteres_unicos_ordenados():
    assert unique("banana") == ["a", "b", "n"]
