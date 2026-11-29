import pytest
from alvo import strange_sort_list


# ---------------------------------------------------------------------------
# R1 — Ordem "estranha": mínimo, máximo restante, mínimo, ...
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1_2_3_4():
    assert strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]


def test_r1_exemplo_docstring_todos_iguais():
    assert strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_r1_exemplo_docstring_lista_vazia():
    assert strange_sort_list([]) == []


def test_r1_lista_unitaria():
    assert strange_sort_list([7]) == [7]


def test_r1_dois_elementos_comeca_pelo_minimo():
    assert strange_sort_list([2, 1]) == [1, 2]


def test_r1_dois_elementos_ordem_crescente():
    assert strange_sort_list([1, 2]) == [1, 2]


def test_r1_tres_elementos_ordem_crescente():
    assert strange_sort_list([1, 2, 3]) == [1, 3, 2]


def test_r1_tres_elementos_ordem_decrescente():
    assert strange_sort_list([3, 2, 1]) == [1, 3, 2]


def test_r1_tres_elementos_desordenados():
    assert strange_sort_list([2, 3, 1]) == [1, 3, 2]


def test_r1_quatro_elementos_desordenados():
    assert strange_sort_list([4, 1, 3, 2]) == [1, 4, 2, 3]


def test_r1_cinco_elementos_alterna_min_max():
    assert strange_sort_list([5, 1, 4, 2, 3]) == [1, 5, 2, 4, 3]


def test_r1_seis_elementos_alterna_min_max():
    assert strange_sort_list([6, 5, 4, 3, 2, 1]) == [1, 6, 2, 5, 3, 4]


# ---------------------------------------------------------------------------
# R1 — Valores repetidos e negativos
# ---------------------------------------------------------------------------

def test_r1_valores_repetidos_mistos():
    assert strange_sort_list([1, 1, 2, 2]) == [1, 2, 1, 2]


def test_r1_valores_repetidos_min_e_max_duplicados():
    assert strange_sort_list([3, 1, 3, 1]) == [1, 3, 1, 3]


def test_r1_inteiros_negativos():
    assert strange_sort_list([-1, -2, -3, -4]) == [-4, -1, -3, -2]


def test_r1_mistura_negativos_e_positivos():
    assert strange_sort_list([-5, 0, 5, -1, 1]) == [-5, 5, -1, 1, 0]


def test_r1_zero_isolado():
    assert strange_sort_list([0]) == [0]


def test_r1_zeros_repetidos():
    assert strange_sort_list([0, 0, 0]) == [0, 0, 0]


def test_r1_grandes_inteiros():
    assert strange_sort_list([10**9, -10**9, 0]) == [-10**9, 10**9, 0]


# ---------------------------------------------------------------------------
# R1 — Comportamento da lista de entrada (efeito colateral atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_e_consumida_pela_funcao():
    # Comportamento atual: a função remove os elementos da lista original.
    entrada = [1, 2, 3, 4]
    strange_sort_list(entrada)
    assert entrada == []


def test_r1_lista_original_vazia_apos_chamada_com_repetidos():
    entrada = [5, 5, 5, 5]
    strange_sort_list(entrada)
    assert entrada == []


def test_r1_resultado_e_nova_lista_independente_da_entrada():
    entrada = [2, 1]
    resultado = strange_sort_list(entrada)
    assert resultado is not entrada


# ---------------------------------------------------------------------------
# R1 — Tipos de retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista():
    assert isinstance(strange_sort_list([1, 2]), list)


def test_r1_retorno_vazio_e_lista():
    assert isinstance(strange_sort_list([]), list)


def test_r1_preserva_quantidade_de_elementos():
    resultado = strange_sort_list([9, 8, 7, 6, 5])
    assert len(resultado) == 5


def test_r1_preserva_multiconjunto_de_elementos():
    entrada = [4, 1, 4, 2, 2]
    resultado = strange_sort_list(list(entrada))
    assert sorted(resultado) == sorted(entrada)


# ---------------------------------------------------------------------------
# Caminhos do código — laço while e alternância do flag `switch`
# ---------------------------------------------------------------------------

def test_caminho_laco_nao_executa_com_lista_vazia():
    assert strange_sort_list([]) == []


def test_caminho_switch_inicia_verdadeiro_pega_minimo_primeiro():
    assert strange_sort_list([10, 20, 0]) == [0, 20, 10]


def test_caminho_switch_alterna_para_falso_pega_maximo_segundo():
    assert strange_sort_list([1, 100, 50]) == [1, 100, 50]


def test_caminho_switch_retorna_a_verdadeiro_no_terceiro_passo():
    assert strange_sort_list([1, 2, 3, 4, 5]) == [1, 5, 2, 4, 3]


def test_caminho_switch_quatro_passos_ciclo_completo():
    assert strange_sort_list([10, 20, 30, 40]) == [10, 40, 20, 30]


def test_caminho_switch_sete_passos_ciclo_com_repeticao():
    assert strange_sort_list([7, 6, 5, 4, 3, 2, 1]) == [1, 7, 2, 6, 3, 5, 4]


# ---------------------------------------------------------------------------
# Caminhos do código — ramo `min(lst) if switch else max(lst)`
# ---------------------------------------------------------------------------

def test_caminho_ramo_min_quando_switch_verdadeiro_lista_unitaria():
    assert strange_sort_list([42]) == [42]


def test_caminho_ramo_max_quando_switch_falso_com_dois_restantes():
    assert strange_sort_list([0, 9, 3]) == [0, 9, 3]


def test_caminho_ramo_min_e_max_mesmo_valor_extremo():
    assert strange_sort_list([2, 2]) == [2, 2]


def test_caminho_remocao_do_primeiro_ocorrencia_de_valor_repetido():
    assert strange_sort_list([3, 3, 1, 1, 2]) == [1, 3, 1, 3, 2]


# ---------------------------------------------------------------------------
# Entradas inválidas — comportamento atual (sem tratamento explícito)
# ---------------------------------------------------------------------------

def test_invalido_none_levanta_type_error():
    with pytest.raises(TypeError):
        strange_sort_list(None)


def test_invalido_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        strange_sort_list(5)


def test_invalido_string_levanta_value_error_por_comparacao_de_tipo():
    # A string é iterável; min() de str funciona, mas list.remove de str
    # não existe, por isso o erro esperado é AttributeError.
    with pytest.raises(AttributeError):
        strange_sort_list("abc")


def test_invalido_lista_com_tipos_misturados_levanta_type_error():
    with pytest.raises(TypeError):
        strange_sort_list([1, "a", 2])


def test_invalido_lista_com_none_misturado_levanta_type_error():
    with pytest.raises(TypeError):
        strange_sort_list([1, None, 2])
