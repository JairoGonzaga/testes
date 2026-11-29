import pytest
from alvo import by_length


# ---------------------------------------------------------------------------
# R1 - Exemplo principal da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_ordenacao_reversao_e_mapeamento():
    arr = [2, 1, 1, 4, 5, 8, 2, 3]
    assert by_length(arr) == ["Eight", "Five", "Four", "Three", "Two", "Two", "One", "One"]


def test_r1_exemplo_docstring_com_numero_estranho_ignorado():
    arr = [1, -1, 55]
    assert by_length(arr) == ["One"]


# ---------------------------------------------------------------------------
# R1 - Entrada vazia (caminho do laço sem iterações)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_lista_vazia():
    assert by_length([]) == []


# ---------------------------------------------------------------------------
# R1 - Mapeamento de cada dígito de 1 a 9 (cada chave do dicionário)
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
def test_r1_cada_digito_mapeia_para_seu_nome(digito, nome):
    assert by_length([digito]) == [nome]


# ---------------------------------------------------------------------------
# R1 - Valores-limite fora do intervalo 1..9 são ignorados
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_zero_e_ignorado():
    assert by_length([0]) == []


def test_r1_abaixo_do_limite_inferior_negativo_e_ignorado():
    assert by_length([-1]) == []


def test_r1_limite_superior_dez_e_ignorado():
    assert by_length([10]) == []


def test_r1_acima_do_limite_superior_e_ignorado():
    assert by_length([11]) == []


def test_r1_valores_fora_do_intervalo_sao_todos_ignorados():
    assert by_length([0, -5, 10, 100, -1, 55]) == []


def test_r1_limites_validos_1_e_9_sao_mapeados_e_vizinhos_invalidos_ignorados():
    # 0 e 10 ficam de fora; 1 e 9 entram (ordem decrescente: Nine antes de One)
    assert by_length([0, 1, 9, 10]) == ["Nine", "One"]


# ---------------------------------------------------------------------------
# R1 - Ordenação decrescente (sorted reverse=True) e repetições
# ---------------------------------------------------------------------------

def test_r1_ordena_em_ordem_decrescente_antes_do_mapeamento():
    assert by_length([1, 2, 3]) == ["Three", "Two", "One"]


def test_r1_ordem_de_entrada_nao_afeta_resultado():
    assert by_length([3, 1, 2]) == ["Three", "Two", "One"]


def test_r1_valores_repetidos_sao_todos_mantidos():
    assert by_length([5, 5, 5]) == ["Five", "Five", "Five"]


def test_r1_todos_os_digitos_em_ordem_crescente_de_entrada():
    assert by_length(list(range(1, 10))) == [
        "Nine", "Eight", "Seven", "Six", "Five", "Four", "Three", "Two", "One"
    ]


def test_r1_todos_os_digitos_em_ordem_decrescente_de_entrada():
    assert by_length(list(range(9, 0, -1))) == [
        "Nine", "Eight", "Seven", "Six", "Five", "Four", "Three", "Two", "One"
    ]


# ---------------------------------------------------------------------------
# R1 - Mistura de válidos e inválidos (ignorados sem quebrar o resultado)
# ---------------------------------------------------------------------------

def test_r1_mistura_validos_e_invalidos_preserva_apenas_validos():
    arr = [2, 0, 7, -3, 10, 4, 99]
    assert by_length(arr) == ["Seven", "Four", "Two"]


def test_r1_apenas_invalidos_retorna_lista_vazia():
    assert by_length([-2, 0, 11, 1000]) == []


# ---------------------------------------------------------------------------
# R1 - Tipos não inteiros: comportamento atual (lançamento de exceção no sorted
# ou chave ausente no dicionário, tratada pelo bare except)
# ---------------------------------------------------------------------------

def test_r1_float_equivalente_a_inteiro_valido_e_mapeado():
    # 2.0 == 2 e hash(2.0) == hash(2), logo a chave do dicionário é encontrada
    assert by_length([2.0]) == ["Two"]


def test_r1_float_nao_inteiro_e_ignorado():
    assert by_length([2.5]) == []


def test_r1_string_numerica_e_ignorada_pelo_except():
    # '2' não é chave do dicionário (chaves são int); KeyError é engolido pelo except
    assert by_length(["2"]) == []


def test_r1_none_na_lista_lanca_type_error_no_sorted():
    with pytest.raises(TypeError):
        by_length([None, 1])


def test_r1_mistura_de_str_e_int_lanca_type_error_no_sorted():
    with pytest.raises(TypeError):
        by_length([1, "2"])


# ---------------------------------------------------------------------------
# R1 - Caminho do try/except: exceção no lookup é engolida, iteração continua
# ---------------------------------------------------------------------------

def test_r1_excecao_no_lookup_nao_interrompe_iteracao():
    # 0 gera KeyError internamente; os demais elementos continuam sendo processados
    assert by_length([9, 0, 1]) == ["Nine", "One"]


# ---------------------------------------------------------------------------
# R1 - Entrada não modificada (sorted cria nova lista)
# ---------------------------------------------------------------------------

def test_r1_lista_de_entrada_nao_e_mutada():
    arr = [3, 1, 2]
    by_length(arr)
    assert arr == [3, 1, 2]


# ---------------------------------------------------------------------------
# R1 - Tipo de retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista_de_strings():
    resultado = by_length([1, 2])
    assert isinstance(resultado, list)
    assert all(isinstance(item, str) for item in resultado)


def test_r1_retorno_e_nova_lista_e_nao_a_entrada():
    arr = [1]
    resultado = by_length(arr)
    assert resultado is not arr
