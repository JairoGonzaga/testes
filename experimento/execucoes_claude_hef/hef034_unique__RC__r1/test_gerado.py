import pytest
from alvo import unique


# R1 — Retorna elementos únicos em ordem crescente (exemplo da docstring)

def test_r1_exemplo_da_docstring():
    assert unique([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [0, 2, 3, 5, 9, 123]


def test_r1_retorna_lista():
    assert isinstance(unique([1, 2, 3]), list)


def test_r1_remove_duplicatas_mantendo_um_de_cada():
    assert unique([1, 1, 1, 1]) == [1]


def test_r1_ordena_ascendente_mesmo_se_entrada_desordenada():
    assert unique([9, 4, 7, 1]) == [1, 4, 7, 9]


def test_r1_ja_ordenada_sem_duplicatas_permanece_igual():
    assert unique([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_r1_ordem_inversa_vira_crescente():
    assert unique([4, 3, 2, 1]) == [1, 2, 3, 4]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert unique([]) == []


def test_r1_elemento_unico_retorna_ele_mesmo():
    assert unique([42]) == [42]


def test_r1_todos_iguais_retorna_um_elemento():
    assert unique([7, 7, 7, 7, 7]) == [7]


def test_r1_negativos_e_zero_ordenados_corretamente():
    assert unique([0, -1, 5, -10, 0, 3, -1]) == [-10, -1, 0, 3, 5]


def test_r1_somente_negativos():
    assert unique([-3, -1, -3, -2]) == [-3, -2, -1]


def test_r1_inteiros_grandes():
    assert unique([10**12, 10**6, 10**12]) == [10**6, 10**12]


def test_r1_valores_limite_inteiros_extremos():
    assert unique([2**31 - 1, -(2**31), 0, 2**31 - 1]) == [-(2**31), 0, 2**31 - 1]


def test_r1_strings_ordenadas_lexicograficamente():
    assert unique(["b", "a", "c", "a"]) == ["a", "b", "c"]


def test_r1_strings_com_maiusculas_e_minusculas_ordem_ascii():
    assert unique(["b", "B", "a", "A"]) == ["A", "B", "a", "b"]


def test_r1_strings_vazias_e_repetidas():
    assert unique(["", "a", "", "b"]) == ["", "a", "b"]


def test_r1_floats_ordenados():
    assert unique([2.5, 1.0, 2.5, -0.5]) == [-0.5, 1.0, 2.5]


def test_r1_tuplas_sao_hashable_e_ordenadas():
    assert unique([(2, 1), (1, 2), (2, 1)]) == [(1, 2), (2, 1)]


def test_r1_booleanos_tratados_como_inteiros_pelo_set():
    # True == 1 e False == 0: o set os colapsa
    assert unique([True, 1, False, 0]) == [False, True]


def test_r1_mistura_de_int_e_float_iguais_colapsa():
    # 1 == 1.0 e hash igual: apenas um permanece (o primeiro inserido no set)
    resultado = unique([1, 1.0, 2])
    assert len(resultado) == 2
    assert 2 in resultado


def test_r1_tuple_de_entrada_retorna_lista():
    assert unique((3, 1, 3, 2)) == [1, 2, 3]


def test_r1_conjunto_de_entrada_retorna_lista_ordenada():
    assert unique({3, 1, 2}) == [1, 2, 3]


def test_r1_nao_modifica_lista_original():
    original = [3, 1, 3]
    unique(original)
    assert original == [3, 1, 3]


def test_r1_resultado_e_nova_instancia():
    entrada = [1, 2]
    assert unique(entrada) is not entrada


def test_r1_grande_volume_com_muitas_repeticoes():
    entrada = list(range(1000)) * 3
    assert unique(entrada) == list(range(1000))


# Entradas inválidas (comportamento atual: exceção propagada do set/sorted)

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        unique(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        unique(5)


def test_r1_lista_com_elementos_nao_hashables_levanta_type_error():
    with pytest.raises(TypeError):
        unique([[1, 2], [1, 2]])


def test_r1_lista_com_dicts_levanta_type_error():
    with pytest.raises(TypeError):
        unique([{"a": 1}])


def test_r1_tipos_mistos_nao_comparaveis_levantam_type_error():
    # set aceita, mas sorted não compara int com str
    with pytest.raises(TypeError):
        unique([1, "a"])
