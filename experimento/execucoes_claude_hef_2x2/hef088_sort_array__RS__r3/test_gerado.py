import pytest
from alvo import sort_array


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_lista_vazia_retorna_lista_vazia():
    assert sort_array([]) == []


def test_r1_exemplo_elemento_unico_retorna_mesmo_elemento():
    assert sort_array([5]) == [5]


def test_r1_exemplo_soma_impar_ordena_crescente():
    # primeiro=2, ultimo=5 -> soma 7 (ímpar) -> crescente
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


def test_r1_exemplo_soma_par_ordena_decrescente():
    # primeiro=2, ultimo=6 -> soma 8 (par) -> decrescente
    assert sort_array([2, 4, 3, 0, 1, 5, 6]) == [6, 5, 4, 3, 2, 1, 0]


# ---------------------------------------------------------------------------
# R1 — Caminho do ramo vazio (len == 0): retorna [] sem ordenar
# ---------------------------------------------------------------------------

def test_r1_ramo_vazio_retorna_lista_nova_vazia():
    entrada = []
    resultado = sort_array(entrada)
    assert resultado == []
    assert resultado is not entrada


# ---------------------------------------------------------------------------
# R1 — Limites da condição de paridade: (primeiro + ultimo) % 2
# ---------------------------------------------------------------------------

def test_r1_soma_par_zero_zero_decrescente():
    # soma 0 (par) -> reverse=True
    assert sort_array([0, 3, 1, 0]) == [3, 1, 0, 0]


def test_r1_soma_impar_zero_um_crescente():
    # soma 1 (ímpar) -> reverse=False
    assert sort_array([0, 3, 1, 1]) == [0, 1, 1, 3]


def test_r1_soma_par_dois_elementos_iguais_paridade_pares():
    # 4 + 4 = 8 (par) -> decrescente
    assert sort_array([4, 1, 2, 4]) == [4, 4, 2, 1]


def test_r1_soma_impar_limite_inferior_um_zero():
    # 1 + 0 = 1 (ímpar) -> crescente
    assert sort_array([1, 9, 0]) == [0, 1, 9]


def test_r1_soma_par_limite_ultimo_elemento_zero():
    # 2 + 0 = 2 (par) -> decrescente
    assert sort_array([2, 5, 0]) == [5, 2, 0]


def test_r1_soma_impar_com_primeiro_maior_que_ultimo():
    # 5 + 2 = 7 (ímpar) -> crescente
    assert sort_array([5, 9, 1, 2]) == [1, 2, 5, 9]


def test_r1_soma_par_com_primeiro_maior_que_ultimo():
    # 6 + 2 = 8 (par) -> decrescente
    assert sort_array([6, 9, 1, 2]) == [9, 6, 2, 1]


# ---------------------------------------------------------------------------
# R1 — Comprimentos especiais (1 e 2 elementos)
# ---------------------------------------------------------------------------

def test_r1_um_elemento_par_soma_dobro_retorna_igual():
    # primeiro == ultimo == 4 -> soma 8 (par) -> decrescente, lista de 1 elemento
    assert sort_array([4]) == [4]


def test_r1_dois_elementos_soma_impar_crescente():
    # 1 + 2 = 3 (ímpar) -> crescente
    assert sort_array([2, 1]) == [1, 2]


def test_r1_dois_elementos_soma_par_decrescente():
    # 1 + 3 = 4 (par) -> decrescente
    assert sort_array([1, 3]) == [3, 1]


# ---------------------------------------------------------------------------
# R1 — Valores grandes e repetidos
# ---------------------------------------------------------------------------

def test_r1_valores_grandes_soma_impar_crescente():
    # 1000 + 1 = 1001 (ímpar)
    assert sort_array([1000, 500, 1]) == [1, 500, 1000]


def test_r1_valores_grandes_soma_par_decrescente():
    # 1000 + 2 = 1002 (par)
    assert sort_array([1000, 500, 2]) == [1000, 500, 2]


def test_r1_elementos_repetidos_soma_par():
    # 3 + 3 = 6 (par) -> decrescente
    assert sort_array([3, 1, 3, 2, 3]) == [3, 3, 3, 2, 1]


def test_r1_elementos_repetidos_soma_impar():
    # 3 + 2 = 5 (ímpar) -> crescente
    assert sort_array([3, 2, 1, 2, 3, 2]) == [1, 2, 2, 2, 3, 3]


# ---------------------------------------------------------------------------
# R1 — Não altera a entrada (cópia)
# ---------------------------------------------------------------------------

def test_r1_nao_altera_lista_original_soma_impar():
    entrada = [2, 4, 3, 0, 1, 5]
    copia = list(entrada)
    sort_array(entrada)
    assert entrada == copia


def test_r1_nao_altera_lista_original_soma_par():
    entrada = [2, 4, 3, 0, 1, 5, 6]
    copia = list(entrada)
    sort_array(entrada)
    assert entrada == copia


def test_r1_retorna_objeto_novo_nao_o_mesmo_da_entrada():
    entrada = [2, 4, 3, 0, 1, 5]
    resultado = sort_array(entrada)
    assert resultado is not entrada


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / tipos não tratados explicitamente
# ---------------------------------------------------------------------------

def test_r1_tupla_entrada_retorna_lista_ordenada():
    # sorted() aceita tupla; soma 1+3=4 (par) -> decrescente
    assert sort_array((1, 3, 2)) == [3, 2, 1]


def test_r1_string_entrada_retorna_caracteres_ordenados():
    # 'a' (97) + 'c' (99) = 196 (par) -> decrescente de caracteres
    assert sort_array("bac") == ["c", "b", "a"]


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(5)


def test_r1_lista_mista_tipos_levanta_type_error():
    # ordenação entre int e str não é suportada
    with pytest.raises(TypeError):
        sort_array([1, "a", 2])
