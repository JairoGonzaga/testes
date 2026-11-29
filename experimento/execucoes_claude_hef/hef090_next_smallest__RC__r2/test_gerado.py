import pytest
from alvo import next_smallest


# ---------------------------------------------------------------------------
# R1 - Retorna o 2º menor elemento distinto da lista; None se não existir.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_lista_crescente():
    assert next_smallest([1, 2, 3, 4, 5]) == 2


def test_r1_exemplo_lista_desordenada():
    assert next_smallest([5, 1, 4, 3, 2]) == 2


def test_r1_exemplo_lista_vazia_retorna_none():
    assert next_smallest([]) is None


def test_r1_exemplo_elementos_iguais_retorna_none():
    assert next_smallest([1, 1]) is None


# Caminho: len(lst) < 2 -> None (ramo verdadeiro do if)
def test_r1_um_elemento_retorna_none():
    assert next_smallest([7]) is None


def test_r1_dois_elementos_distintos_retorna_maior():
    # Limite: exatamente 2 elementos distintos -> ramo falso, retorna lst[1]
    assert next_smallest([1, 2]) == 2


def test_r1_dois_elementos_distintos_invertidos():
    assert next_smallest([2, 1]) == 2


# Deduplicação via set: o 2º menor é contado em valores distintos
def test_r1_duplicatas_nao_contam_como_segundo_menor():
    assert next_smallest([1, 1, 1, 2]) == 2


def test_r1_todos_iguais_muitos_elementos_retorna_none():
    assert next_smallest([3, 3, 3, 3, 3]) is None


def test_r1_duplicatas_do_menor_seguidas_de_outro_valor():
    assert next_smallest([2, 2, 5, 5, 9]) == 5


def test_r1_menor_repetido_nao_e_segundo():
    assert next_smallest([1, 1, 2, 3]) == 2


# Valores negativos e zero (ordenação numérica, não lexicográfica)
def test_r1_valores_negativos():
    assert next_smallest([-5, -1, -3]) == -3


def test_r1_zero_e_negativos():
    assert next_smallest([0, -1, 5]) == 0


def test_r1_inteiros_grandes():
    assert next_smallest([10**12, 10**9, 10**15]) == 10**12


def test_r1_ordenacao_numerica_nao_lexicografica():
    # Lexicograficamente "10" < "9"; numericamente 9 < 10
    assert next_smallest([10, 9]) == 10
    assert next_smallest([100, 9, 10]) == 10


# Posição do 2º menor independe da ordem de entrada
@pytest.mark.parametrize(
    "lst, esperado",
    [
        ([3, 1, 2], 2),
        ([2, 3, 1], 2),
        ([1, 3, 2], 2),
        ([9, 8, 7, 6, 5], 6),
        ([4, 4, 1, 1, 2, 2], 2),
    ],
)
def test_r1_posicao_do_segundo_menor_independe_da_ordem(lst, esperado):
    assert next_smallest(lst) == esperado


# Não modifica a lista original (sorted cria cópia)
def test_r1_nao_altera_lista_de_entrada():
    lst = [5, 1, 4, 3, 2]
    next_smallest(lst)
    assert lst == [5, 1, 4, 3, 2]


# Tuplas são iteráveis e aceitas pelo set/sorted
def test_r1_aceita_tupla_como_iteravel():
    assert next_smallest((5, 1, 4, 3, 2)) == 2


def test_r1_tupla_com_um_elemento_retorna_none():
    assert next_smallest((1,)) is None


# Entradas inválidas: o código atual não valida tipos; fixa o comportamento
def test_r1_none_como_entrada_levanta_type_error():
    with pytest.raises(TypeError):
        next_smallest(None)


def test_r1_elementos_nao_comparaveis_levantam_type_error():
    with pytest.raises(TypeError):
        next_smallest([1, "a"])


def test_r1_elementos_nao_hashaveis_levantam_type_error():
    with pytest.raises(TypeError):
        next_smallest([[1], [2]])


def test_r1_float_misturado_com_int():
    # Float e int são comparáveis e hashaveis: 1 == 1.0 colapsa no set
    assert next_smallest([1, 1.0, 2.5]) == 2.5
