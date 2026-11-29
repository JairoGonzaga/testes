import pytest

from alvo import by_length


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_principal_da_docstring():
    arr = [2, 1, 1, 4, 5, 8, 2, 3]
    assert by_length(arr) == ["Eight", "Five", "Four", "Three", "Two", "Two", "One", "One"]


def test_r1_array_vazio_retorna_lista_vazia():
    assert by_length([]) == []


def test_r1_numeros_estranhos_sao_ignorados_exemplo_da_docstring():
    arr = [1, -1, 55]
    assert by_length(arr) == ["One"]


# ---------------------------------------------------------------------------
# R1 - Caminho do dicionário: cada dígito 1..9 é mapeado para seu nome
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


def test_r1_todos_os_digitos_de_1_a_9_em_ordem_invertida():
    arr = list(range(1, 10))
    assert by_length(arr) == [
        "Nine", "Eight", "Seven", "Six", "Five",
        "Four", "Three", "Two", "One",
    ]


# ---------------------------------------------------------------------------
# R1 - Valores-limite de fora do intervalo 1..9 (devem ser ignorados)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("valor_fora", [0, 10, -1, -9, 55, 100])
def test_r1_valor_fora_do_intervalo_1_a_9_e_ignorado(valor_fora):
    assert by_length([valor_fora]) == []


def test_r1_limite_inferior_0_ignorado_e_1_aceito():
    assert by_length([0, 1]) == ["One"]


def test_r1_limite_superior_9_aceito_e_10_ignorado():
    assert by_length([9, 10]) == ["Nine"]


def test_r1_limites_negativos_ignorados_mesmo_com_magnitude_valida():
    assert by_length([-1, -5, -9]) == []


# ---------------------------------------------------------------------------
# R1 - Ordenação decrescente (sorted reverse=True) seguida de mapeamento
# ---------------------------------------------------------------------------

def test_r1_resultado_segue_ordem_decrescente_dos_inteiros():
    assert by_length([1, 9, 5]) == ["Nine", "Five", "One"]


def test_r1_ordem_de_entrada_nao_afeta_resultado():
    assert by_length([3, 1, 2]) == by_length([1, 2, 3])
    assert by_length([3, 1, 2]) == ["Three", "Two", "One"]


def test_r1_duplicatas_sao_preservadas():
    assert by_length([2, 2, 2]) == ["Two", "Two", "Two"]


def test_r1_mistura_validos_e_invalidos_mantem_apenas_validos_ordenados():
    arr = [2, 1, 1, 4, 5, 8, 2, 3, 0, 10, -3, 55]
    assert by_length(arr) == ["Eight", "Five", "Four", "Three", "Two", "Two", "One", "One"]


def test_r1_valores_invalidos_nao_geram_excecao():
    # Caminho do try/except: KeyError é silenciosamente ignorado
    try:
        resultado = by_length([100, -100, 0, 999])
    except Exception as exc:  # pragma: no cover
        pytest.fail(f"Não deveria lançar exceção, lançou {exc!r}")
    assert resultado == []


# ---------------------------------------------------------------------------
# R1 - Caminho de retorno: lista vazia de entrada e de saída
# ---------------------------------------------------------------------------

def test_r1_somente_invalidos_retorna_lista_vazia():
    assert by_length([0, 10, -1, 42]) == []


def test_r1_retorno_e_sempre_uma_lista():
    assert isinstance(by_length([]), list)
    assert isinstance(by_length([1]), list)
    assert isinstance(by_length([0]), list)


def test_r1_nao_modifica_lista_de_entrada():
    arr = [2, 1, 5]
    copia = list(arr)
    by_length(arr)
    assert arr == copia
