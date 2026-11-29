import pytest
from alvo import next_smallest


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_lista_crescente():
    assert next_smallest([1, 2, 3, 4, 5]) == 2


def test_r1_exemplo_docstring_lista_desordenada():
    assert next_smallest([5, 1, 4, 3, 2]) == 2


def test_r1_exemplo_docstring_lista_vazia_retorna_none():
    assert next_smallest([]) is None


def test_r1_exemplo_docstring_elementos_iguais_retorna_none():
    assert next_smallest([1, 1]) is None


# ---------------------------------------------------------------------------
# R1 - Caminho: len(lst) < 2 (ramo None), incluindo valores-limite
# ---------------------------------------------------------------------------

def test_r1_lista_com_um_elemento_retorna_none():
    # limite inferior de len(lst) < 2
    assert next_smallest([7]) is None


def test_r1_lista_com_dois_elementos_distintos_no_limite_retorna_segundo():
    # limite superior de len(lst) < 2: exatamente 2 valores únicos -> não é None
    assert next_smallest([1, 2]) == 2


def test_r1_lista_com_dois_elementos_distintos_desordenados():
    assert next_smallest([9, 3]) == 9


def test_r1_lista_com_tres_elementos_iguais_retorna_none():
    # após set() restam 1 valor único -> ramo None
    assert next_smallest([4, 4, 4]) is None


# ---------------------------------------------------------------------------
# R1 - Caminho: ramo de retorno lst[1] (len >= 2)
# ---------------------------------------------------------------------------

def test_r1_retorna_segundo_menor_com_valores_repetidos():
    # duplicatas são removidas pelo set antes de indexar
    assert next_smallest([1, 1, 2, 2, 3]) == 2


def test_r1_retorna_segundo_menor_com_negativos():
    assert next_smallest([-5, -1, -3, 0]) == -3


def test_r1_retorna_segundo_menor_com_zero_como_menor():
    assert next_smallest([0, 10, 5]) == 5


def test_r1_retorna_segundo_menor_quando_minimo_repetido():
    # 1 aparece várias vezes; o segundo distinto ainda é 2
    assert next_smallest([1, 1, 1, 2]) == 2


def test_r1_lista_grande_retorna_segundo_menor_unico():
    lst = list(range(100, 0, -1))  # 100..1
    assert next_smallest(lst) == 2


# ---------------------------------------------------------------------------
# R1 - Entradas de tipo e conteúdo tratadas pelo código atual
# ---------------------------------------------------------------------------

def test_r1_aceita_tupla_como_entrada():
    assert next_smallest((5, 1, 4, 3, 2)) == 2


def test_r1_aceita_conjunto_como_entrada():
    assert next_smallest({3, 1, 2}) == 2


def test_r1_conjunto_de_um_elemento_retorna_none():
    assert next_smallest({42}) is None


def test_r1_aceita_gerador_como_entrada():
    assert next_smallest(x for x in [3, 1, 2]) == 2


def test_r1_lista_de_floats_retorna_segundo_menor():
    assert next_smallest([2.5, 1.5, 3.5]) == 2.5


def test_r1_lista_mista_int_float_retorna_segundo_menor():
    assert next_smallest([1, 2.0, 3]) == 2.0


def test_r1_string_como_entrada_retorna_segundo_menor_caractere():
    # comportamento atual: sorted(set("bca")) -> ['a', 'b', 'c']
    assert next_smallest("bca") == "b"


def test_r1_lista_de_strings_retorna_segunda_menor_string():
    assert next_smallest(["pear", "apple", "banana"]) == "banana"


def test_r1_lista_com_none_e_inteiros_levanta_typeerror():
    # sorted() não compara None com int
    with pytest.raises(TypeError):
        next_smallest([1, None, 2])


def test_r1_lista_com_tipos_incomparaveis_levanta_typeerror():
    with pytest.raises(TypeError):
        next_smallest([1, "a"])


def test_r1_entrada_none_levanta_typeerror():
    # set(None) não é iterável
    with pytest.raises(TypeError):
        next_smallest(None)


def test_r1_entrada_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        next_smallest(5)


def test_r1_nao_modifica_lista_original():
    original = [5, 1, 4, 3, 2]
    copia = list(original)
    next_smallest(original)
    assert original == copia
