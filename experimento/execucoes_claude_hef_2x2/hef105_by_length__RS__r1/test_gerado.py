import pytest
from alvo import by_length


# ---------------------------------------------------------------------------
# R1 — Ordenar inteiros entre 1 e 9 (inclusive), inverter o resultado e
#      substituir cada dígito pelo seu nome correspondente.
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    arr = [2, 1, 1, 4, 5, 8, 2, 3]
    assert by_length(arr) == ["Eight", "Five", "Four", "Three", "Two", "Two", "One", "One"]


def test_r1_todos_os_digitos_de_um_a_nove_em_ordem_crescente():
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert by_length(arr) == [
        "Nine", "Eight", "Seven", "Six", "Five", "Four", "Three", "Two", "One",
    ]


def test_r1_todos_os_digitos_de_um_a_nove_em_ordem_decrescente():
    arr = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    assert by_length(arr) == [
        "Nine", "Eight", "Seven", "Six", "Five", "Four", "Three", "Two", "One",
    ]


def test_r1_ordem_de_saida_e_decrescente_pelo_valor():
    arr = [3, 1, 2]
    assert by_length(arr) == ["Three", "Two", "One"]


def test_r1_elementos_repetidos_sao_preservados():
    arr = [5, 5, 5]
    assert by_length(arr) == ["Five", "Five", "Five"]


def test_r1_mistura_repetidos_e_distintos():
    arr = [2, 1, 1, 4, 5, 8, 2, 3]
    result = by_length(arr)
    assert result.count("Two") == 2
    assert result.count("One") == 2
    assert len(result) == 8


def test_r1_um_unico_elemento_valido():
    assert by_length([7]) == ["Seven"]


def test_r1_resultado_e_lista():
    assert isinstance(by_length([1, 2]), list)


def test_r1_nao_modifica_a_lista_de_entrada():
    arr = [3, 1, 2]
    original = list(arr)
    by_length(arr)
    assert arr == original


# ---------------------------------------------------------------------------
# R2 — Lista vazia retorna lista vazia.
# ---------------------------------------------------------------------------

def test_r2_lista_vazia_retorna_lista_vazia():
    assert by_length([]) == []


def test_r2_lista_vazia_retorna_nova_lista_do_tipo_list():
    result = by_length([])
    assert result == []
    assert isinstance(result, list)


# ---------------------------------------------------------------------------
# R3 — Valores estranhos (fora de 1..9) são ignorados.
# ---------------------------------------------------------------------------

def test_r3_exemplo_da_docstring_com_valores_estranhos():
    arr = [1, -1, 55]
    assert by_length(arr) == ["One"]


def test_r3_zero_e_ignorado():
    assert by_length([0]) == []


def test_r3_zero_misturado_com_validos():
    assert by_length([0, 1, 0]) == ["One"]


def test_r3_negativos_sao_ignorados():
    assert by_length([-1, -5, -9]) == []


def test_r3_negativo_misturado_com_validos():
    assert by_length([-1, 3, -2]) == ["Three"]


def test_r3_valor_dez_e_ignorado():
    assert by_length([10]) == []


def test_r3_valores_grandes_sao_ignorados():
    assert by_length([55, 100, 999]) == []


def test_r3_apenas_valores_invalidos_retorna_vazio():
    assert by_length([0, -1, 10, 55]) == []


# --- Valores-limite de R1/R3 ---------------------------------------------

def test_r3_limite_inferior_zero_fora_e_um_dentro():
    assert by_length([0, 1]) == ["One"]


def test_r3_limite_superior_nove_dentro_e_dez_fora():
    assert by_length([9, 10]) == ["Nine"]


def test_r3_limite_um_e_nove_ambos_validos():
    assert by_length([1, 9]) == ["Nine", "One"]


def test_r3_limite_menos_um_fora():
    assert by_length([-1, 1]) == ["One"]


# ---------------------------------------------------------------------------
# Tipos de entrada não inteiros (comportamento atual do código).
# O código usa dict lookup com try/except genérico, então:
#   - floats iguais a inteiros do dicionário (ex.: 2.0) são encontrados
#   - outros valores não encontrados são ignorados silenciosamente
# ---------------------------------------------------------------------------

def test_r3_float_com_valor_inteiro_equivalente_e_aceito():
    assert by_length([2.0]) == ["Two"]


def test_r3_float_nao_inteiro_e_ignorado():
    assert by_length([2.5]) == []


def test_r3_string_e_ignorada():
    assert by_length(["1", "2"]) == []


def test_r3_none_e_ignorado():
    assert by_length([None]) == []


def test_r3_bool_true_equivale_a_um():
    # True == 1 e hash(True) == hash(1), logo a busca no dict encontra "One".
    assert by_length([True]) == ["One"]


def test_r3_bool_false_equivale_a_zero_e_e_ignorado():
    assert by_length([False]) == []


def test_r3_mistura_de_tipos_validos_e_invalidos():
    assert by_length([1, "2", None, 3.0, 4.5, -1]) == ["Three", "One"]


# ---------------------------------------------------------------------------
# Caminhos de erro / entradas inválidas da estrutura da entrada.
# ---------------------------------------------------------------------------

def test_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        by_length(None)


def test_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        by_length(5)


def test_entrada_string_nao_levanta_erro_e_ignora_caracteres():
    # sorted("123") -> ['3','2','1'], nenhum é chave do dict (chaves são int)
    assert by_length("123") == []


def test_entrada_tupla_funciona_como_iteravel():
    assert by_length((2, 1)) == ["Two", "One"]


def test_entrada_conjunto_funciona_como_iteravel():
    assert by_length({3}) == ["Three"]


def test_entrada_gerador_funciona_como_iteravel():
    assert by_length(x for x in [1, 2]) == ["Two", "One"]
