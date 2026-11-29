import pytest

from alvo import by_length


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_ordenacao_reversao_e_nomes():
    arr = [2, 1, 1, 4, 5, 8, 2, 3]
    assert by_length(arr) == ["Eight", "Five", "Four", "Three", "Two", "Two", "One", "One"]


def test_r1_exemplo_docstring_array_vazio():
    assert by_length([]) == []


def test_r1_exemplo_docstring_numeros_estranhos_ignorados():
    assert by_length([1, -1, 55]) == ["One"]


# ---------------------------------------------------------------------------
# R1 - Mapeamento de cada digito 1..9 para seu nome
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
def test_r1_mapeamento_de_cada_digito_para_nome(digito, nome):
    assert by_length([digito]) == [nome]


# ---------------------------------------------------------------------------
# R1 - Valores-limite fora do intervalo 1..9 (ignorados)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_zero_e_ignorado():
    assert by_length([0]) == []


def test_r1_abaixo_do_limite_inferior_menos_um_e_ignorado():
    assert by_length([-1]) == []


def test_r1_limite_superior_dez_e_ignorado():
    assert by_length([10]) == []


def test_r1_acima_do_limite_superior_e_ignorado():
    assert by_length([11]) == []


def test_r1_limites_validos_1_e_9_sao_incluidos_e_vizinhos_ignorados():
    assert by_length([0, 1, 9, 10]) == ["Nine", "One"]


# ---------------------------------------------------------------------------
# R1 - Ordenacao decrescente (sorted reverse=True) seguida de mapeamento
# ---------------------------------------------------------------------------

def test_r1_ordem_decrescente_com_elementos_distintos():
    assert by_length([1, 2, 3]) == ["Three", "Two", "One"]


def test_r1_ordem_decrescente_independe_da_ordem_de_entrada():
    assert by_length([3, 1, 2]) == ["Three", "Two", "One"]


def test_r1_elementos_repetidos_sao_todos_mantidos():
    assert by_length([5, 5, 5]) == ["Five", "Five", "Five"]


def test_r1_elementos_repetidos_com_ordem_mista():
    assert by_length([2, 9, 2, 9]) == ["Nine", "Nine", "Two", "Two"]


# ---------------------------------------------------------------------------
# R1 - Filtragem mista (validos e invalidos no mesmo array)
# ---------------------------------------------------------------------------

def test_r1_mistura_validos_e_invalidos_mantem_apenas_validos():
    assert by_length([0, 1, 10, 5, -3, 9, 100]) == ["Nine", "Five", "One"]


def test_r1_todos_invalidos_resulta_em_lista_vazia():
    assert by_length([0, -1, 10, 11, 100, -50]) == []


def test_r1_todos_validos_sem_invalidos():
    assert by_length([1, 2, 3, 4, 5, 6, 7, 8, 9]) == [
        "Nine", "Eight", "Seven", "Six", "Five", "Four", "Three", "Two", "One",
    ]


# ---------------------------------------------------------------------------
# R1 - Caminho do array vazio (laco nao executa)
# ---------------------------------------------------------------------------

def test_r1_array_vazio_retorna_lista_vazia_do_tipo_list():
    resultado = by_length([])
    assert resultado == []
    assert isinstance(resultado, list)


# ---------------------------------------------------------------------------
# R1 - Entradas invalidas tratadas pelo try/except (tipos nao hashables/ausentes)
# ---------------------------------------------------------------------------

def test_r1_entrada_float_inteira_nao_mapeia_por_chave_inexistente():
    # 2.0 == 2 e hash(2.0) == hash(2), entao o dicionario o encontra.
    assert by_length([2.0]) == ["Two"]


def test_r1_entrada_float_fracionaria_e_ignorada():
    assert by_length([2.5]) == []


def test_r1_entrada_bool_true_mapeia_para_um():
    # True == 1 e hash(True) == hash(1)
    assert by_length([True]) == ["One"]


def test_r1_entrada_bool_false_e_ignorada():
    # False == 0, fora do intervalo 1..9
    assert by_length([False]) == []


def test_r1_entrada_string_numerica_e_ignorada():
    assert by_length(["5"]) == []


def test_r1_entrada_none_e_ignorada_pelo_except():
    # sorted() com None misturado a inteiros levanta TypeError antes do laco;
    # com um unico None, sorted nao compara e o laco tenta dic[None] -> KeyError.
    assert by_length([None]) == []


def test_r1_string_no_meio_de_inteiros_levanta_typeerror():
    # sorted() compara elementos; int vs str levanta TypeError e nao e capturado.
    with pytest.raises(TypeError):
        by_length([1, "2", 3])


def test_r1_none_misturado_com_inteiros_levanta_typeerror():
    with pytest.raises(TypeError):
        by_length([1, None, 3])


# ---------------------------------------------------------------------------
# R1 - Nao mutacao do array de entrada (sorted cria copia)
# ---------------------------------------------------------------------------

def test_r1_nao_modifica_lista_de_entrada():
    arr = [3, 1, 2]
    by_length(arr)
    assert arr == [3, 1, 2]


# ---------------------------------------------------------------------------
# R1 - Tipo de retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_sempre_lista_de_strings():
    resultado = by_length([1, 2, 3])
    assert isinstance(resultado, list)
    assert all(isinstance(item, str) for item in resultado)
