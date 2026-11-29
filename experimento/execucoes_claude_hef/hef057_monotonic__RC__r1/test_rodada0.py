import pytest

from alvo import monotonic


# ---------------------------------------------------------------------------
# R1 — Retorna True se os elementos forem monotonicamente crescentes ou decrescentes
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_crescente():
    # Exemplo da docstring: sequência estritamente crescente
    assert monotonic([1, 2, 4, 20]) is True


def test_r1_exemplo_docstring_nao_monotonica():
    # Exemplo da docstring: sobe, desce e sobe de novo
    assert monotonic([1, 20, 4, 10]) is False


def test_r1_exemplo_docstring_decrescente():
    # Exemplo da docstring: sequência estritamente decrescente
    assert monotonic([4, 1, 0, -10]) is True


# ---------------------------------------------------------------------------
# R1 — Caminho "crescente" (primeira condição do if verdadeira)
# ---------------------------------------------------------------------------

def test_r1_crescente_estrito():
    assert monotonic([1, 2, 3, 4, 5]) is True


def test_r1_crescente_com_valores_repetidos():
    # sorted() é não decrescente: repetições são aceitas como crescentes
    assert monotonic([1, 1, 2, 2, 3]) is True


def test_r1_todos_iguais_retorna_true():
    # Lista constante é igual a sorted() e a sorted(reverse=True)
    assert monotonic([7, 7, 7, 7]) is True


# ---------------------------------------------------------------------------
# R1 — Caminho "decrescente" (segunda condição do if verdadeira)
# ---------------------------------------------------------------------------

def test_r1_decrescente_estrito():
    assert monotonic([5, 4, 3, 2, 1]) is True


def test_r1_decrescente_com_valores_repetidos():
    assert monotonic([9, 9, 5, 5, 1]) is True


# ---------------------------------------------------------------------------
# R1 — Caminho "nenhuma condição" (retorno False)
# ---------------------------------------------------------------------------

def test_r1_oscilante_retorna_false():
    assert monotonic([1, 3, 2]) is False


def test_r1_pico_no_meio_retorna_false():
    assert monotonic([1, 5, 2]) is False


def test_r1_vale_no_meio_retorna_false():
    assert monotonic([5, 1, 4]) is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite de tamanho da lista
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_true():
    # [] == sorted([]) e [] == sorted([], reverse=True)
    assert monotonic([]) is True


def test_r1_um_elemento_retorna_true():
    assert monotonic([42]) is True


def test_r1_dois_elementos_crescentes_true():
    assert monotonic([1, 2]) is True


def test_r1_dois_elementos_decrescentes_true():
    assert monotonic([2, 1]) is True


def test_r1_dois_elementos_iguais_true():
    assert monotonic([3, 3]) is True


# ---------------------------------------------------------------------------
# R1 — Valores-limite de comparação (ambos os lados da igualdade)
# ---------------------------------------------------------------------------

def test_r1_quase_crescente_com_um_elemento_fora_de_ordem_false():
    # Só o último elemento quebra a ordem crescente
    assert monotonic([1, 2, 3, 2]) is False


def test_r1_quase_decrescente_com_um_elemento_fora_de_ordem_false():
    assert monotonic([3, 2, 1, 2]) is False


def test_r1_primeiro_elemento_fora_de_ordem_false():
    assert monotonic([2, 1, 3, 4]) is False


def test_r1_ultimo_par_igual_em_crescente_true():
    # Ordem crescente com último par igual ainda é monotônica
    assert monotonic([1, 2, 3, 3]) is True


def test_r1_ultimo_par_igual_em_decrescente_true():
    assert monotonic([3, 2, 1, 1]) is True


# ---------------------------------------------------------------------------
# R1 — Tipos de elementos e valores negativos / ponto flutuante
# ---------------------------------------------------------------------------

def test_r1_negativos_crescentes_true():
    assert monotonic([-10, -5, 0, 5]) is True


def test_r1_negativos_decrescentes_true():
    assert monotonic([0, -1, -2, -3]) is True


def test_r1_floats_crescentes_true():
    assert monotonic([0.1, 0.5, 1.25]) is True


def test_r1_floats_nao_monotonicos_false():
    assert monotonic([0.1, 0.5, 0.2]) is False


def test_r1_strings_crescentes_true():
    # sorted() funciona com strings: ordenação lexicográfica
    assert monotonic(["a", "b", "c"]) is True


def test_r1_strings_decrescentes_true():
    assert monotonic(["c", "b", "a"]) is True


def test_r1_strings_nao_monotonicas_false():
    assert monotonic(["a", "c", "b"]) is False


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas: tipos mistos não comparáveis levantam TypeError
# ---------------------------------------------------------------------------

def test_r1_tipos_mistos_levantam_typeerror():
    # sorted() não consegue comparar int com str
    with pytest.raises(TypeError):
        monotonic([1, "a", 2])


def test_r1_none_na_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        monotonic([1, None, 2])


# ---------------------------------------------------------------------------
# R1 — Entrada que não é lista: comportamento atual com tupla e iteráveis
# ---------------------------------------------------------------------------

def test_r1_tupla_crescente_retorna_false():
    # Comparação "l == sorted(l)" é False porque tupla != lista
    assert monotonic((1, 2, 3)) is False


def test_r1_tupla_vazia_retorna_false():
    assert monotonic(()) is False


def test_r1_none_levanta_typeerror():
    # sorted(None) levanta TypeError
    with pytest.raises(TypeError):
        monotonic(None)
