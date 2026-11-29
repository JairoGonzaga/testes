import pytest

from alvo import max_element


# R1 — Retorna o maior elemento da lista (exemplos da docstring)

def test_r1_exemplo_docstring_simples():
    assert max_element([1, 2, 3]) == 3


def test_r1_exemplo_docstring_com_negativos_e_repeticoes():
    assert max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == 123


# R1 — Caminhos do laço e do if (e > m)

def test_r1_lista_com_um_unico_elemento_retorna_o_proprio_elemento():
    # Laço executa uma vez; if nunca é verdadeiro; retorna l[0].
    assert max_element([7]) == 7


def test_r1_maximo_no_primeiro_elemento_if_nunca_verdadeiro():
    # m = l[0] já é o máximo; nenhuma atualização ocorre.
    assert max_element([10, 1, 2, 3]) == 10


def test_r1_maximo_no_ultimo_elemento_if_verdadeiro_no_fim():
    assert max_element([1, 2, 3, 10]) == 10


def test_r1_maximo_no_meio_da_lista():
    assert max_element([1, 9, 4, 2]) == 9


def test_r1_lista_crescente():
    assert max_element([1, 2, 3, 4, 5]) == 5


def test_r1_lista_decrescente():
    assert max_element([5, 4, 3, 2, 1]) == 5


def test_r1_multiplas_atualizacoes_de_m_mantem_o_maior():
    # m muda várias vezes: 1 -> 4 -> 6 -> 9 ; depois 8 não atualiza.
    assert max_element([1, 4, 6, 9, 8]) == 9


# R1 — Comparação estrita (e > m): valores iguais ao máximo

def test_r1_elementos_iguais_ao_maximo_retorna_o_valor():
    assert max_element([3, 3, 3]) == 3


def test_r1_duplicata_do_maximo_nao_altera_resultado():
    assert max_element([2, 8, 8, 5]) == 8


def test_r1_igualdade_no_inicio_e_no_fim():
    assert max_element([4, 1, 4]) == 4


# R1 — Valores negativos e zero (limites das comparações)

def test_r1_todos_negativos_retorna_o_menos_negativo():
    assert max_element([-5, -3, -10, -4]) == -3


def test_r1_negativos_com_zero_retorna_zero():
    assert max_element([-1, -2, 0, -3]) == 0


def test_r1_zero_no_inicio_com_positivos_depois():
    assert max_element([0, 1, 2]) == 2


def test_r1_zero_no_inicio_com_negativos_depois():
    assert max_element([0, -1, -2]) == 0


def test_r1_negativo_logo_abaixo_de_zero_no_limite():
    assert max_element([-1, 0]) == 0
    assert max_element([0, -1]) == 0


def test_r1_positivo_logo_acima_de_zero_no_limite():
    assert max_element([0, 1]) == 1
    assert max_element([1, 0]) == 1


# R1 — Tipos numéricos variados

def test_r1_floats():
    assert max_element([1.5, 2.25, -0.5]) == 2.25


def test_r1_mistura_int_e_float():
    assert max_element([1, 2.5, 2]) == 2.5


def test_r1_inteiros_grandes():
    assert max_element([10**12, 10**9, 10**15]) == 10**15


# R1 — Entrada inválida: lista vazia

def test_r1_lista_vazia_levanta_indexerror():
    # O código acessa l[0] antes do laço; lista vazia gera IndexError.
    with pytest.raises(IndexError):
        max_element([])


# R1 — Entradas não-numéricas / comportamento com outros tipos comparáveis

def test_r1_strings_retornam_maior_na_ordem_lexicografica():
    assert max_element(["apple", "banana", "cherry"]) == "cherry"


def test_r1_tuplas_comparaveis():
    assert max_element([(1, 2), (1, 3), (0, 9)]) == (1, 3)


def test_r1_tipos_incomparaveis_levantam_typeerror():
    # Comparação entre int e str não é suportada pelo código.
    with pytest.raises(TypeError):
        max_element([1, "a"])


def test_r1_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        max_element(5)


def test_r1_lista_de_none_levanta_typeerror():
    with pytest.raises(TypeError):
        max_element([None, None])


# R1 — A função não modifica a lista de entrada

def test_r1_nao_modifica_a_lista_original():
    entrada = [3, 1, 4, 1, 5]
    copia = list(entrada)
    max_element(entrada)
    assert entrada == copia
