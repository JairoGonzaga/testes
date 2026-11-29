import pytest

from alvo import unique


# R1 - Retorna os elementos únicos de uma lista, em ordem crescente

def test_r1_exemplo_da_docstring():
    assert unique([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [0, 2, 3, 5, 9, 123]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert unique([]) == []


def test_r1_um_unico_elemento():
    assert unique([7]) == [7]


def test_r1_todos_elementos_iguais_retorna_um_elemento():
    assert unique([4, 4, 4, 4]) == [4]


def test_r1_sem_duplicatas_apenas_ordena():
    assert unique([3, 1, 2]) == [1, 2, 3]


def test_r1_ja_ordenada_sem_duplicatas_permanece_igual():
    assert unique([1, 2, 3]) == [1, 2, 3]


def test_r1_ordem_decrescente_de_entrada_vira_crescente():
    assert unique([9, 7, 5, 3, 1]) == [1, 3, 5, 7, 9]


def test_r1_resultado_e_ordenado_crescente():
    resultado = unique([10, -1, 5, 5, 0, -1])
    assert resultado == sorted(resultado)


def test_r1_resultado_nao_tem_duplicatas():
    resultado = unique([2, 2, 3, 3, 3, 1])
    assert len(resultado) == len(set(resultado))


def test_r1_retorna_tipo_list():
    assert isinstance(unique([3, 1, 3]), list)


# R1 - Valores-limite e casos especiais de números

def test_r1_inteiro_zero():
    assert unique([0, 0, 0]) == [0]


def test_r1_negativos_e_positivos():
    assert unique([-3, 2, -3, 0, 2, -1]) == [-3, -1, 0, 2]


def test_r1_apenas_negativos():
    assert unique([-1, -5, -1, -3]) == [-5, -3, -1]


def test_r1_inteiros_grandes():
    assert unique([10**12, 10**6, 10**12]) == [10**6, 10**12]


def test_r1_menos_um_e_um_e_zero_na_fronteira_do_sinal():
    assert unique([1, -1, 0, 1, -1]) == [-1, 0, 1]


def test_r1_floats_inteiros_e_equivalentes_sao_deduplicados():
    # 1 == 1.0 e hash(1) == hash(1.0): set colapsa os dois
    assert unique([1, 1.0, 2]) == [1, 2]


def test_r1_floats_distintos_sao_mantidos_e_ordenados():
    assert unique([2.5, 1.5, 2.5, 0.5]) == [0.5, 1.5, 2.5]


def test_r1_booleanos_sao_tratados_como_inteiros():
    # True == 1 e False == 0 para set e sorted
    assert unique([True, False, 1, 0]) == [False, True]


# R1 - Strings e outros tipos hasheáveis

def test_r1_strings_ordenadas_lexicograficamente():
    assert unique(["b", "a", "c", "a"]) == ["a", "b", "c"]


def test_r1_string_vazia_e_considerada_elemento():
    assert unique(["", "a", ""]) == ["", "a"]


def test_r1_maiusculas_e_minusculas_sao_distintas():
    assert unique(["A", "a", "A"]) == ["A", "a"]


def test_r1_tuplas_hasheaveis_sao_deduplicadas_e_ordenadas():
    assert unique([(2, 1), (1, 2), (2, 1)]) == [(1, 2), (2, 1)]


# R1 - Entradas inválidas / não tratadas explicitamente

def test_r1_mistura_de_tipos_incomparaveis_levanta_typeerror():
    # sorted() não compara int com str
    with pytest.raises(TypeError):
        unique([1, "a"])


def test_r1_elementos_nao_hasheaveis_levantam_typeerror():
    # set() exige elementos hasheáveis
    with pytest.raises(TypeError):
        unique([[1, 2], [1, 2]])


def test_r1_dicionario_como_elemento_levanta_typeerror():
    with pytest.raises(TypeError):
        unique([{"a": 1}])


def test_r1_none_como_entrada_levanta_typeerror():
    with pytest.raises(TypeError):
        unique(None)


def test_r1_string_como_entrada_retorna_caracteres_unicos_ordenados():
    # strings são iteráveis: o comportamento atual é tratá-las como sequência de caracteres
    assert unique("banana") == ["a", "b", "n"]


def test_r1_tupla_como_entrada_e_aceita():
    assert unique((3, 1, 3)) == [1, 3]


def test_r1_conjunto_como_entrada_e_aceito():
    assert unique({3, 1}) == [1, 3]
