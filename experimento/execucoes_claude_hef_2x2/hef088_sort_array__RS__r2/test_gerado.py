import pytest
from alvo import sort_array


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_lista_vazia():
    assert sort_array([]) == []


def test_r1_exemplo_elemento_unico():
    assert sort_array([5]) == [5]


def test_r1_exemplo_soma_impar_ordem_crescente():
    # first=2, last=5 -> soma 7 (ímpar) -> crescente
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


def test_r1_exemplo_soma_par_ordem_decrescente():
    # first=2, last=6 -> soma 8 (par) -> decrescente
    assert sort_array([2, 4, 3, 0, 1, 5, 6]) == [6, 5, 4, 3, 2, 1, 0]


# ---------------------------------------------------------------------------
# R1 — Caminho `len(array) == 0` (retorno antecipado [])
# ---------------------------------------------------------------------------

def test_r1_caminho_lista_vazia_retorna_nova_lista_vazia():
    resultado = sort_array([])
    assert resultado == []
    assert isinstance(resultado, list)


def test_r1_caminho_lista_vazia_nao_depende_de_soma_de_extremos():
    # Sem elementos não há first/last; o retorno deve ser sempre []
    assert sort_array([]) == []


# ---------------------------------------------------------------------------
# R1 — Caminho elemento único: array[0] + array[-1] == 2*x
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("valor, esperado", [
    (0, [0]),    # soma 0 (par) -> reverse=True, lista de 1 elem não muda
    (1, [1]),    # soma 2 (par)
    (2, [2]),    # soma 4 (par)
    (7, [7]),    # soma 14 (par)
])
def test_r1_elemento_unico_soma_sempre_par(valor, esperado):
    assert sort_array([valor]) == esperado


# ---------------------------------------------------------------------------
# R1 — Paridade da soma first+last: limites ímpar/par
# ---------------------------------------------------------------------------

def test_r1_soma_impar_limite_inferior_crescente():
    # first=0, last=1 -> soma 1 (ímpar, menor soma ímpar) -> crescente
    assert sort_array([0, 3, 2, 1]) == [0, 1, 2, 3]


def test_r1_soma_par_limite_inferior_decrescente():
    # first=0, last=0 -> soma 0 (par, menor soma possível) -> decrescente
    assert sort_array([0, 3, 2, 0]) == [3, 2, 0, 0]


def test_r1_soma_impar_logo_acima_de_par():
    # first=1, last=2 -> soma 3 (ímpar) -> crescente
    assert sort_array([1, 5, 4, 2]) == [1, 2, 4, 5]


def test_r1_soma_par_logo_acima_de_impar():
    # first=1, last=3 -> soma 4 (par) -> decrescente
    assert sort_array([1, 5, 4, 3]) == [5, 4, 3, 1]


def test_r1_soma_par_com_dois_elementos_iguais():
    # first=last=4 -> soma 8 (par) -> decrescente
    assert sort_array([4, 4]) == [4, 4]


def test_r1_soma_impar_com_dois_elementos():
    # first=2, last=3 -> soma 5 (ímpar) -> crescente
    assert sort_array([3, 2]) == [2, 3]


def test_r1_soma_par_com_dois_elementos():
    # first=1, last=3 -> soma 4 (par) -> decrescente
    assert sort_array([1, 3]) == [3, 1]


# ---------------------------------------------------------------------------
# R1 — Não altera o array original (cópia)
# ---------------------------------------------------------------------------

def test_r1_nao_modifica_array_original_ordem_crescente():
    original = [2, 4, 3, 0, 1, 5]
    copia_antes = list(original)
    sort_array(original)
    assert original == copia_antes


def test_r1_nao_modifica_array_original_ordem_decrescente():
    original = [2, 4, 3, 0, 1, 5, 6]
    copia_antes = list(original)
    sort_array(original)
    assert original == copia_antes


def test_r1_retorna_objeto_distinto_do_original():
    original = [2, 4, 3, 0, 1, 5]
    resultado = sort_array(original)
    assert resultado is not original


# ---------------------------------------------------------------------------
# R1 — Elementos repetidos e ordem
# ---------------------------------------------------------------------------

def test_r1_elementos_repetidos_soma_impar():
    # first=1, last=2 -> soma 3 (ímpar) -> crescente
    assert sort_array([1, 2, 2, 1, 2]) == [1, 1, 2, 2, 2]


def test_r1_elementos_repetidos_soma_par():
    # first=2, last=2 -> soma 4 (par) -> decrescente
    assert sort_array([2, 1, 1, 2, 2]) == [2, 2, 2, 1, 1]


def test_r1_todos_elementos_iguais():
    assert sort_array([3, 3, 3, 3]) == [3, 3, 3, 3]


def test_r1_array_ja_ordenado_crescente_com_soma_impar():
    assert sort_array([0, 1, 2, 3]) == [0, 1, 2, 3]


def test_r1_array_ja_ordenado_decrescente_com_soma_par():
    assert sort_array([5, 4, 3, 5]) == [5, 5, 4, 3]


def test_r1_zeros():
    # first=0, last=0 -> soma 0 (par) -> decrescente; iguais, resultado idêntico
    assert sort_array([0, 0, 0]) == [0, 0, 0]


# ---------------------------------------------------------------------------
# R1 — Valores grandes
# ---------------------------------------------------------------------------

def test_r1_valores_grandes_soma_impar():
    # first=1000, last=1001 -> soma 2001 (ímpar) -> crescente
    assert sort_array([1000, 5, 999, 1001]) == [5, 999, 1000, 1001]


def test_r1_valores_grandes_soma_par():
    # first=1000, last=1000 -> soma 2000 (par) -> decrescente
    assert sort_array([1000, 5, 999, 1000]) == [1000, 1000, 999, 5]


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: sem validação explícita)
# ---------------------------------------------------------------------------

def test_r1_entrada_tupla_nao_e_tratada_e_levanta_tipo_nao_list():
    # O código usa len() e indexação, funciona com tupla, mas retorna list
    resultado = sort_array((2, 4, 3, 0, 1, 5))
    assert resultado == [0, 1, 2, 3, 4, 5]
    assert isinstance(resultado, list)


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(5)


def test_r1_entrada_string_ordena_caracteres():
    # str com first='a'(97)+last='c'(99)=196 (par) -> decrescente
    assert sort_array("abc") == ["c", "b", "a"]


def test_r1_lista_com_tipos_mistos_levanta_type_error():
    # sorted() não compara int com str
    with pytest.raises(TypeError):
        sort_array([1, "a", 2])
