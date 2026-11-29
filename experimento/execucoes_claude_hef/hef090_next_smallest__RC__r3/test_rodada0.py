import pytest
from alvo import next_smallest


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_lista_crescente():
    assert next_smallest([1, 2, 3, 4, 5]) == 2


def test_r1_exemplo_lista_desordenada():
    assert next_smallest([5, 1, 4, 3, 2]) == 2


def test_r1_exemplo_lista_vazia_retorna_none():
    assert next_smallest([]) is None


def test_r1_exemplo_elementos_iguais_retorna_none():
    assert next_smallest([1, 1]) is None


# ---------------------------------------------------------------------------
# R2 - Caminho `len(lst) < 2` (ramo None) - valores-limite de tamanho
# ---------------------------------------------------------------------------

def test_r2_lista_vazia_tamanho_zero_retorna_none():
    assert next_smallest([]) is None


def test_r2_lista_com_um_elemento_retorna_none():
    assert next_smallest([7]) is None


def test_r2_lista_com_dois_elementos_distintos_no_limite_retorna_segundo():
    # Limite exato: len(set) == 2 -> nao cai no ramo None
    assert next_smallest([1, 2]) == 2


def test_r2_lista_com_dois_elementos_iguais_retorna_none():
    # len(set) == 1 -> cai no ramo None
    assert next_smallest([3, 3]) is None


def test_r2_muitos_elementos_iguais_retorna_none():
    assert next_smallest([4, 4, 4, 4, 4]) is None


def test_r2_um_distinto_repetido_muitas_vezes_retorna_none():
    assert next_smallest([9, 9, 9]) is None


# ---------------------------------------------------------------------------
# R3 - Caminho de retorno `lst[1]` apos ordenacao e deduplicacao
# ---------------------------------------------------------------------------

def test_r3_retorna_segundo_menor_lista_crescente():
    assert next_smallest([10, 20, 30]) == 20


def test_r3_retorna_segundo_menor_lista_decrescente():
    assert next_smallest([30, 20, 10]) == 20


def test_r3_retorna_segundo_menor_com_negativos():
    assert next_smallest([-5, -1, -3]) == -3


def test_r3_retorna_segundo_menor_misturando_sinais():
    assert next_smallest([0, -2, 5, -7]) == -2


def test_r3_ignora_duplicatas_do_menor_valor():
    # set -> [1, 2, 3]; segundo menor = 2
    assert next_smallest([1, 1, 1, 2, 3]) == 2


def test_r3_ignora_duplicatas_no_segundo_valor():
    # set -> [1, 2, 3]; segundo menor = 2 (nao 1)
    assert next_smallest([1, 2, 2, 2, 3]) == 2


def test_r3_duplicatas_nao_deslocam_o_resultado():
    assert next_smallest([5, 5, 8, 8, 9, 9]) == 8


def test_r3_retorna_elemento_nao_o_indice():
    assert next_smallest([100, 50]) == 100


def test_r3_valor_zero_como_segundo_menor():
    assert next_smallest([-1, 0, 4]) == 0


def test_r3_valores_grandes():
    assert next_smallest([10**9, 10**6, 10**12]) == 10**9


def test_r3_lista_com_um_negativo_e_positivos():
    assert next_smallest([3, -10, 3, 2]) == 2


def test_r3_tupla_de_entrada_nao_alterada():
    # Comportamento atual: sorted(set(...)) aceita qualquer iteravel
    assert next_smallest((4, 2, 9)) == 4


def test_r3_nao_modifica_lista_original():
    entrada = [5, 1, 4, 3, 2]
    copia = list(entrada)
    next_smallest(entrada)
    assert entrada == copia


# ---------------------------------------------------------------------------
# R4 - Entradas invalidas / tipos nao tratados explicitamente
# ---------------------------------------------------------------------------

def test_r4_lista_com_none_levanta_typeerror():
    # sorted() nao compara None com int
    with pytest.raises(TypeError):
        next_smallest([1, None, 2])


def test_r4_lista_com_strings_levanta_typeerror_por_mistura():
    with pytest.raises(TypeError):
        next_smallest([1, "a"])


def test_r4_lista_so_de_strings_comparaveis_retorna_segunda_string():
    assert next_smallest(["b", "a", "c"]) == "b"


def test_r4_none_como_entrada_levanta_typeerror():
    with pytest.raises(TypeError):
        next_smallest(None)


def test_r4_inteiro_como_entrada_levanta_typeerror():
    with pytest.raises(TypeError):
        next_smallest(5)


def test_r4_float_misturado_com_int_compara_normalmente():
    assert next_smallest([2.5, 1, 3]) == 2.5
