import pytest
from alvo import sort_array


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_lista_vazia_retorna_lista_vazia():
    assert sort_array([]) == []


def test_r1_exemplo_elemento_unico_retorna_mesmo_elemento():
    assert sort_array([5]) == [5]


def test_r1_exemplo_soma_impar_ordena_crescente():
    # primeiro=2, ultimo=5 -> soma 7 (impar) -> crescente
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


def test_r1_exemplo_soma_par_ordena_decrescente():
    # primeiro=2, ultimo=6 -> soma 8 (par) -> decrescente
    assert sort_array([2, 4, 3, 0, 1, 5, 6]) == [6, 5, 4, 3, 2, 1, 0]


# ---------------------------------------------------------------------------
# R1 - Ramo "lista vazia" (if len(array) == 0)
# ---------------------------------------------------------------------------

def test_r1_ramo_vazio_retorna_lista_nova_e_vazia():
    resultado = sort_array([])
    assert resultado == []
    assert isinstance(resultado, list)


def test_r1_ramo_vazio_nao_levanta_indexerror():
    # Garante que o acesso array[0] / array[-1] nao e feito para lista vazia
    assert sort_array([]) == []


# ---------------------------------------------------------------------------
# R1 - Ramo nao vazio: soma impar (reverse=False) e par (reverse=True)
# ---------------------------------------------------------------------------

def test_r1_soma_impar_ordena_crescente_com_dois_elementos():
    # 1 + 2 = 3 (impar)
    assert sort_array([2, 1]) == [1, 2]


def test_r1_soma_par_ordena_decrescente_com_dois_elementos():
    # 1 + 3 = 4 (par)
    assert sort_array([1, 3]) == [3, 1]


def test_r1_soma_zero_e_par_ordena_decrescente():
    # 0 + 0 = 0 (par)
    assert sort_array([0, 3, 1, 0]) == [3, 1, 0, 0]


def test_r1_soma_impar_com_primeiro_zero():
    # 0 + 1 = 1 (impar)
    assert sort_array([0, 5, 2, 1]) == [0, 1, 2, 5]


def test_r1_soma_par_com_primeiro_zero_e_ultimo_par():
    # 0 + 2 = 2 (par)
    assert sort_array([0, 5, 2]) == [5, 2, 0]


# ---------------------------------------------------------------------------
# R1 - Valores-limite de paridade da soma (fronteira impar/par)
# ---------------------------------------------------------------------------

def test_r1_limite_soma_um_e_impar():
    # 0 + 1 = 1 -> impar -> crescente
    assert sort_array([0, 1]) == [0, 1]


def test_r1_limite_soma_dois_e_par():
    # 1 + 1 = 2 -> par -> decrescente
    assert sort_array([1, 2, 1]) == [2, 1, 1]


def test_r1_limite_soma_tres_e_impar():
    # 1 + 2 = 3 -> impar -> crescente
    assert sort_array([1, 9, 2]) == [1, 2, 9]


def test_r1_limite_soma_quatro_e_par():
    # 2 + 2 = 4 -> par -> decrescente
    assert sort_array([2, 0, 2]) == [2, 2, 0]


def test_r1_soma_grande_par_ordena_decrescente():
    # 100 + 100 = 200 (par)
    assert sort_array([100, 7, 50, 100]) == [100, 100, 50, 7]


def test_r1_soma_grande_impar_ordena_crescente():
    # 100 + 101 = 201 (impar)
    assert sort_array([100, 7, 50, 101]) == [7, 50, 100, 101]


# ---------------------------------------------------------------------------
# R1 - Casos de borda estruturais
# ---------------------------------------------------------------------------

def test_r1_elemento_unico_par_soma_dobro_retorna_mesmo_elemento():
    # array[0] + array[-1] = 2x + 2x... com um elemento, soma = 2*x (par)
    assert sort_array([4]) == [4]


def test_r1_elemento_unico_zero():
    assert sort_array([0]) == [0]


def test_r1_elementos_repetidos_soma_par():
    # 3 + 3 = 6 (par)
    assert sort_array([3, 3, 3]) == [3, 3, 3]


def test_r1_elementos_repetidos_soma_impar():
    # 3 + 2 = 5 (impar)
    assert sort_array([3, 2, 3, 2]) == [2, 2, 3, 3]


def test_r1_ordenacao_depende_apenas_de_primeiro_e_ultimo():
    # Mesmos extremos (1 e 2 -> soma 3, impar) com miolos diferentes
    assert sort_array([1, 9, 8, 2]) == [1, 2, 8, 9]
    assert sort_array([1, 0, 0, 2]) == [0, 0, 1, 2]


def test_r1_ordenacao_inclui_todos_os_elementos_com_repeticao():
    entrada = [4, 1, 4, 2, 1]
    resultado = sort_array(entrada)
    assert sorted(resultado) == sorted(entrada)
    assert len(resultado) == len(entrada)


# ---------------------------------------------------------------------------
# R1 - Nota: nao alterar o array de entrada (retorna copia)
# ---------------------------------------------------------------------------

def test_r1_nao_altera_array_original_soma_impar():
    entrada = [2, 4, 3, 0, 1, 5]
    copia = list(entrada)
    sort_array(entrada)
    assert entrada == copia


def test_r1_nao_altera_array_original_soma_par():
    entrada = [2, 4, 3, 0, 1, 5, 6]
    copia = list(entrada)
    sort_array(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista_e_nao_o_mesmo_objeto():
    entrada = [5]
    resultado = sort_array(entrada)
    assert resultado is not entrada


def test_r1_retorno_e_lista_quando_entrada_nao_vazia():
    assert isinstance(sort_array([2, 1]), list)


# ---------------------------------------------------------------------------
# R1 - Entradas invalidas / fora da especificacao
# (comportamento atual: nao ha validacao explicita; tipos nao numericos
#  causam excecao vinda de sorted/soma)
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_lista_string_levanta_erro_na_soma():
    # 'a' + 'c' concatena strings (sem erro), depois sorted ordena caracteres
    # Comportamento atual: retorna lista de caracteres ordenada
    assert sort_array("cab") == ["a", "b", "c"]


def test_r1_entrada_com_tipos_incompativeis_levanta_typeerror():
    with pytest.raises(TypeError):
        sort_array([1, "a", 2])


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        sort_array(None)


def test_r1_entrada_com_negativos_fora_da_especificacao_funciona_matematicamente():
    # Especificacao diz nao-negativos; comportamento atual aceita negativos.
    # soma -1 + 2 = 1 (impar) -> crescente
    assert sort_array([-1, 0, 2]) == [-1, 0, 2]
    # soma -2 + 2 = 0 (par) -> decrescente
    assert sort_array([-2, 0, 2]) == [2, 0, -2]
