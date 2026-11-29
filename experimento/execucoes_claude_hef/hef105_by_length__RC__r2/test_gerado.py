import pytest
from alvo import by_length


# ---------------------------------------------------------------------------
# R1 - Exemplo da docstring: ordenar, inverter e mapear dígitos 1-9 para nomes
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_principal():
    arr = [2, 1, 1, 4, 5, 8, 2, 3]
    assert by_length(arr) == ["Eight", "Five", "Four", "Three", "Two", "Two", "One", "One"]


def test_r1_exemplo_docstring_com_valor_estranho():
    arr = [1, -1, 55]
    assert by_length(arr) == ["One"]


def test_r1_nao_modifica_lista_de_entrada():
    arr = [2, 1, 1, 4, 5, 8, 2, 3]
    copia = list(arr)
    by_length(arr)
    assert arr == copia


# ---------------------------------------------------------------------------
# R1 - Mapeamento individual de cada dígito 1..9 (todos os ramos do dicionário)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "digito, nome",
    [
        (1, "One"),
        (2, "Two"),
        (3, "Three"),
        (4, "Four"),
        (5, "Five"),
        (6, "Six"),
        (7, "Seven"),
        (8, "Eight"),
        (9, "Nine"),
    ],
)
def test_r1_mapeamento_de_cada_digito(digito, nome):
    assert by_length([digito]) == [nome]


def test_r1_todos_os_digitos_de_1_a_9_em_ordem_reversa():
    arr = list(range(1, 10))
    assert by_length(arr) == [
        "Nine", "Eight", "Seven", "Six", "Five", "Four", "Three", "Two", "One",
    ]


def test_r1_todos_os_digitos_embaralhados():
    arr = [5, 9, 1, 7, 3, 8, 2, 6, 4]
    assert by_length(arr) == [
        "Nine", "Eight", "Seven", "Six", "Five", "Four", "Three", "Two", "One",
    ]


# ---------------------------------------------------------------------------
# R1 - Ordenação decrescente e preservação de repetições
# ---------------------------------------------------------------------------

def test_r1_repeticoes_sao_mantidas():
    arr = [3, 3, 3]
    assert by_length(arr) == ["Three", "Three", "Three"]


def test_r1_ordenacao_decrescente_com_repeticoes_misturadas():
    arr = [1, 9, 1, 9, 5]
    assert by_length(arr) == ["Nine", "Nine", "Five", "One", "One"]


def test_r1_ordem_de_entrada_nao_afeta_resultado():
    a = [4, 2, 8, 1]
    b = [1, 8, 2, 4]
    assert by_length(a) == by_length(b) == ["Eight", "Four", "Two", "One"]


# ---------------------------------------------------------------------------
# R1 - Lista vazia (caminho sem iterações do laço)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_lista_vazia():
    assert by_length([]) == []


def test_r1_lista_vazia_retorna_tipo_list():
    assert isinstance(by_length([]), list)


# ---------------------------------------------------------------------------
# R1 - Valores-limite fora do intervalo 1..9 (ramo do except: ignora)
# ---------------------------------------------------------------------------

def test_r1_zero_e_ignorado():
    assert by_length([0]) == []


def test_r1_limite_inferior_menos_um_e_ignorado():
    assert by_length([-1]) == []


def test_r1_limite_superior_mais_um_e_ignorado():
    assert by_length([10]) == []


def test_r1_valores_logo_fora_dos_limites_sao_ignorados_e_limites_mantidos():
    arr = [0, 1, 9, 10, -1]
    assert by_length(arr) == ["Nine", "One"]


def test_r1_numeros_grandes_sao_ignorados():
    assert by_length([55, 100, 999]) == []


def test_r1_numeros_negativos_sao_ignorados():
    assert by_length([-5, -9, -100]) == []


def test_r1_apenas_valores_invalidos_retorna_lista_vazia():
    assert by_length([0, 10, -3, 42]) == []


def test_r1_valor_invalido_misturado_com_validos():
    arr = [1, -1, 55]
    assert by_length(arr) == ["One"]


# ---------------------------------------------------------------------------
# R1 - Entradas não inteiras (comportamento atual: são ignoradas pelo except)
# ---------------------------------------------------------------------------

def test_r1_float_equivalente_a_inteiro_valido_e_mapeado():
    # 2.0 == 2 e hash(2.0) == hash(2), logo a chave do dicionário casa.
    assert by_length([2.0]) == ["Two"]


def test_r1_float_nao_inteiro_e_ignorado():
    assert by_length([2.5]) == []


def test_r1_string_e_ignorada():
    assert by_length(["1"]) == []


def test_r1_none_e_ignorado():
    assert by_length([None]) == []


def test_r1_bool_true_mapeia_para_um():
    # True == 1 e hash(True) == hash(1): comportamento atual do dicionário.
    assert by_length([True]) == ["One"]


def test_r1_bool_false_e_ignorado():
    # False == 0, fora do intervalo 1..9.
    assert by_length([False]) == []




# ---------------------------------------------------------------------------
# R1 - Entradas que causam erro de tipo no sorted (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_lista_com_tipos_incomparaveis_levanta_typeerror():
    with pytest.raises(TypeError):
        by_length([1, "a"])


def test_r1_none_como_argumento_levanta_typeerror():
    with pytest.raises(TypeError):
        by_length(None)
