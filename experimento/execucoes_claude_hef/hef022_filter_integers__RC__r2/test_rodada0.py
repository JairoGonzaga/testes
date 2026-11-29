import pytest
from typing import Any, List

from alvo import filter_integers


# ---------------------------------------------------------------------------
# R1 — Filtrar somente inteiros de uma lista de valores Python arbitrários
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_com_string_float_e_int():
    # Exemplo literal da docstring
    assert filter_integers(['a', 3.14, 5]) == [5]


def test_r1_exemplo_da_docstring_com_varios_tipos_mistos():
    # Exemplo literal da docstring
    assert filter_integers([1, 2, 3, 'abc', {}, []]) == [1, 2, 3]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Caminho: laço executa zero vezes
    assert filter_integers([]) == []


def test_r1_lista_so_com_inteiros_retorna_todos_na_mesma_ordem():
    assert filter_integers([3, 1, 2]) == [3, 1, 2]


def test_r1_lista_sem_inteiros_retorna_lista_vazia():
    assert filter_integers(['a', 'b', 1.0, None, [], {}]) == []


def test_r1_preserva_ordem_original_dos_inteiros():
    assert filter_integers([5, 'x', 2, 9.0, 1, None, 7]) == [5, 2, 1, 7]


def test_r1_preserva_repeticoes_de_inteiros():
    assert filter_integers([1, 1, 2, 2, 2]) == [1, 1, 2, 2, 2]


# ---------------------------------------------------------------------------
# R1 — Valores-limite numéricos (fronteira de isinstance(x, int))
# ---------------------------------------------------------------------------

def test_r1_zero_e_incluido():
    # Fronteira inferior de inteiros não negativos
    assert filter_integers([0]) == [0]


def test_r1_inteiros_negativos_sao_incluidos():
    assert filter_integers([-1, -100, 0, 1]) == [-1, -100, 0, 1]


def test_r1_inteiro_negativo_limite_menos_um_incluido():
    assert filter_integers([-1]) == [-1]


def test_r1_inteiro_um_incluido():
    assert filter_integers([1]) == [1]


def test_r1_inteiros_grandes_sao_incluidos():
    grande = 10 ** 30
    assert filter_integers([grande, -grande]) == [grande, -grande]


def test_r1_float_com_valor_inteiro_nao_e_incluido():
    # 5.0 tem valor inteiro mas tipo float: isinstance(5.0, int) é False
    assert filter_integers([5.0, 5]) == [5]


def test_r1_float_zero_nao_e_incluido():
    assert filter_integers([0.0, 0]) == [0]


def test_r1_float_nan_e_infinito_nao_sao_incluidos():
    assert filter_integers([float('nan'), float('inf'), float('-inf'), 4]) == [4]


def test_r1_complexo_nao_e_incluido():
    assert filter_integers([1j, 2 + 0j, 3]) == [3]


# ---------------------------------------------------------------------------
# R1 — Booleanos (subclasse de int em Python: isinstance(True, int) é True)
# ---------------------------------------------------------------------------

def test_r1_booleano_true_e_considerado_inteiro():
    # Comportamento atual: bool é subclasse de int, logo é mantido
    assert filter_integers([True]) == [True]


def test_r1_booleano_false_e_considerado_inteiro():
    assert filter_integers([False]) == [False]


def test_r1_booleanos_misturados_com_inteiros_sao_mantidos():
    resultado = filter_integers([True, 'a', 2, False, 3.0])
    assert resultado == [True, 2, False]


def test_r1_booleano_preserva_tipo_bool_no_resultado():
    resultado = filter_integers([True, 1])
    assert type(resultado[0]) is bool
    assert type(resultado[1]) is int


# ---------------------------------------------------------------------------
# R1 — Tipos não numéricos e entradas "inválidas" (tratadas como não inteiros)
# ---------------------------------------------------------------------------

def test_r1_strings_que_parecem_inteiros_sao_descartadas():
    assert filter_integers(['1', '2', '3']) == []


def test_r1_none_e_descartado():
    assert filter_integers([None, 1, None]) == [1]


def test_r1_containers_sao_descartados():
    assert filter_integers([[1], (2,), {3}, {'k': 4}, 5]) == [5]


def test_r1_bytes_ssao_descartados():
    assert filter_integers([b'1', bytearray(b'2'), 3]) == [3]


def test_r1_objeto_customizado_nao_e_inteiro_e_descartado():
    class Qualquer:
        pass

    obj = Qualquer()
    assert filter_integers([obj, 7]) == [7]


def test_r1_subclasse_de_int_e_considerada_inteiro():
    class MeuInt(int):
        pass

    valor = MeuInt(42)
    resultado = filter_integers([valor, 'x'])
    assert resultado == [42]
    assert isinstance(resultado[0], MeuInt)


# ---------------------------------------------------------------------------
# R1 — Entrada: tipos de iterável e não-mutação da lista original
# ---------------------------------------------------------------------------

def test_r1_nao_modifica_lista_de_entrada():
    entrada = [1, 'a', 2.0, 3]
    copia = list(entrada)
    filter_integers(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista_e_nao_a_mesma_referencia():
    entrada = [1, 2, 3]
    resultado = filter_integers(entrada)
    assert resultado is not entrada


def test_r1_resultado_e_do_tipo_list():
    assert isinstance(filter_integers([1, 'a']), list)


def test_r1_aceita_tupla_como_iteravel_de_entrada():
    # Função itera sobre qualquer iterável; comportamento atual aceita tupla
    assert filter_integers((1, 'a', 2)) == [1, 2]


def test_r1_aceita_gerador_como_iteravel_de_entrada():
    gerador = (x for x in [1, 'a', 2])
    assert filter_integers(gerador) == [1, 2]


def test_r1_aceita_range_como_iteravel_de_entrada():
    assert filter_integers(range(3)) == [0, 1, 2]


def test_r1_lista_aninhada_nao_e_achatada():
    # Apenas o nível superior é filtrado
    assert filter_integers([[1, 2], 3]) == [3]


# ---------------------------------------------------------------------------
# R1 — Tamanho da entrada (caminhos com laço de 1 e de muitos elementos)
# ---------------------------------------------------------------------------

def test_r1_um_unico_elemento_inteiro():
    assert filter_integers([10]) == [10]


def test_r1_um_unico_elemento_nao_inteiro():
    assert filter_integers(['10']) == []


def test_r1_entrada_grande_mista():
    entrada = []
    for i in range(1000):
        entrada.append(i)
        entrada.append(f'str{i}')
    resultado = filter_integers(entrada)
    assert resultado == list(range(1000))


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ([], []),
        ([1], [1]),
        ([1.0], []),
        (['a'], []),
        ([1, 'a'], [1]),
        (['a', 1], [1]),
        ([0, -0], [0, 0]),
    ],
)
def test_r1_parametrizado_casos_de_fronteira(entrada: List[Any], esperado: List[int]):
    assert filter_integers(entrada) == esperado
