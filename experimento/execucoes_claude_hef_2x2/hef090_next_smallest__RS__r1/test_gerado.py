import pytest
from alvo import next_smallest


# R1 — Retorna o 2º menor elemento distinto da lista; None se não existir.

# Exemplos da docstring
def test_r1_exemplo_ordenado():
    assert next_smallest([1, 2, 3, 4, 5]) == 2


def test_r1_exemplo_desordenado():
    assert next_smallest([5, 1, 4, 3, 2]) == 2


def test_r1_exemplo_lista_vazia_retorna_none():
    assert next_smallest([]) is None


def test_r1_exemplo_duplicados_iguais_retorna_none():
    assert next_smallest([1, 1]) is None


# Caminho: len(lst) < 2 (ramo verdadeiro) — lista com 0 ou 1 elemento distinto
def test_r1_lista_com_um_unico_elemento_retorna_none():
    assert next_smallest([7]) is None


def test_r1_lista_com_varios_iguais_retorna_none():
    assert next_smallest([3, 3, 3, 3]) is None


def test_r1_lista_vazia_com_limite_zero_retorna_none():
    assert next_smallest([]) is None


# Caminho: len(lst) < 2 (ramo falso) — limite exato de 2 elementos distintos
def test_r1_exatamente_dois_distintos_retorna_segundo():
    assert next_smallest([1, 2]) == 2


def test_r1_exatamente_dois_distintos_invertidos_retorna_segundo():
    assert next_smallest([2, 1]) == 2


# Limite: deduplicação (set) — o 2º menor é o 2º distinto, não o 2º na lista
def test_r1_duplicatas_nao_contam_como_segundo_menor():
    assert next_smallest([1, 1, 2]) == 2


def test_r1_duplicatas_do_menor_ignoradas():
    assert next_smallest([2, 2, 2, 5, 5, 9]) == 5


def test_r1_ordem_original_nao_afeta_resultado():
    assert next_smallest([9, 5, 2, 2, 1]) == 2


# Valores negativos, zero e mistura de sinais
def test_r1_inteiros_negativos():
    assert next_smallest([-5, -1, -3]) == -3


def test_r1_misto_negativos_e_positivos():
    assert next_smallest([10, -2, 0, 7]) == 0


def test_r1_zero_como_segundo_menor():
    assert next_smallest([-1, 0, 4]) == 0


def test_r1_zero_como_menor_elemento():
    assert next_smallest([0, 3]) == 3


# Valores grandes e repetidos em grande volume
def test_r1_valores_grandes():
    assert next_smallest([10**9, 10**12, 10**6]) == 10**9


def test_r1_lista_longa_com_muitas_repeticoes():
    lst = [4] * 1000 + [1] * 1000 + [2] * 1000
    assert next_smallest(lst) == 2


def test_r1_lista_longa_ordem_decrescente():
    lst = list(range(100, 0, -1))
    assert next_smallest(lst) == 2


# Entradas com tipos diferentes de int (comportamento atual com sorted/set)
def test_r1_floats_inteiros_equivalentes_a_inteiros():
    assert next_smallest([3.0, 1.0, 2.0]) == 2.0


def test_r1_mistura_int_e_float_retorna_valor_do_tipo_original():
    result = next_smallest([1, 2.5, 3])
    assert result == 2.5
    assert isinstance(result, float)


def test_r1_booleanos_tratados_como_inteiros():
    # True == 1 e False == 0 no set/sorted
    assert next_smallest([True, False, True]) is True


# Entradas inválidas: tipos não comparáveis levantam TypeError
def test_r1_elementos_nao_comparaveis_levantam_typeerror():
    with pytest.raises(TypeError):
        next_smallest([1, "a", 3])


def test_r1_elementos_nao_hashaveis_levantam_typeerror():
    with pytest.raises(TypeError):
        next_smallest([[1], [2]])


def test_r1_none_dentro_da_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        next_smallest([1, None, 3])


# Entrada que não é lista: comportamento do set/sorted sobre iteráveis
def test_r1_tupla_e_aceita_como_iteravel():
    assert next_smallest((5, 1, 4, 3, 2)) == 2


def test_r1_string_como_iteravel_de_caracteres():
    # sorted(set("cba")) == ['a', 'b', 'c'] -> segundo é 'b'
    assert next_smallest("cba") == "b"


def test_r1_set_como_entrada():
    assert next_smallest({4, 2, 9}) == 4


def test_r1_none_como_entrada_levanta_typeerror():
    with pytest.raises(TypeError):
        next_smallest(None)
