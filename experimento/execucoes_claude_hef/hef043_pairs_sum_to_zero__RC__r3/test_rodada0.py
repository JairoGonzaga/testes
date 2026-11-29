import pytest

from alvo import pairs_sum_to_zero


# ---------------------------------------------------------------------------
# R1 — Retorna True se existirem dois elementos DISTINTOS (por posição) na
#      lista cuja soma seja zero; caso contrário, False.
# ---------------------------------------------------------------------------


# Exemplos da docstring (R1)

def test_r1_docstring_exemplo_sem_par_com_zero():
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_docstring_exemplo_sem_par_com_duplicata():
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False


def test_r1_docstring_exemplo_sem_nenhum_par_negativo():
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_docstring_exemplo_com_par_valido():
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True


def test_r1_docstring_exemplo_lista_com_um_elemento():
    assert pairs_sum_to_zero([1]) is False


# Caminho: laço externo/interno não executa (lista vazia ou um elemento)

def test_r1_lista_vazia_retorna_false():
    assert pairs_sum_to_zero([]) is False


def test_r1_um_elemento_zero_retorna_false():
    # Um único zero não forma par com elemento distinto
    assert pairs_sum_to_zero([0]) is False


def test_r1_um_elemento_negativo_retorna_false():
    assert pairs_sum_to_zero([-7]) is False


# Caminho: par encontrado no primeiro par de índices (i=0, j=1)

def test_r1_par_nas_primeiras_posicoes():
    assert pairs_sum_to_zero([3, -3]) is True


def test_r1_par_nas_primeiras_posicoes_com_mais_elementos():
    assert pairs_sum_to_zero([5, -5, 10, 20]) is True


# Caminho: par encontrado no final da lista (último par de índices)

def test_r1_par_no_final_da_lista():
    assert pairs_sum_to_zero([1, 2, 3, 4, -4]) is True


def test_r1_par_envolvendo_ultimo_elemento_e_primeiro():
    assert pairs_sum_to_zero([-9, 1, 2, 9]) is True


# Caminho: par com o próprio elemento (não permitido — elementos devem ser distintos)

def test_r1_zero_sozinho_nao_pareia_consigo_mesmo():
    # 0 + 0 == 0, mas só há um zero: não são dois elementos distintos
    assert pairs_sum_to_zero([0, 1, 2]) is False


def test_r1_zero_repetido_forma_par_valido():
    # Dois zeros em posições distintas somam zero
    assert pairs_sum_to_zero([0, 0]) is True


def test_r1_zero_repetido_em_lista_maior():
    assert pairs_sum_to_zero([4, 0, 9, 0]) is True


# Caminho: soma diferente de zero em ambos os sentidos (limites ±1)

def test_r1_soma_um_nao_e_zero():
    assert pairs_sum_to_zero([1, 0]) is False


def test_r1_soma_menos_um_nao_e_zero():
    assert pairs_sum_to_zero([-1, 0]) is False


def test_r1_soma_um_com_par_positivo_e_negativo():
    # 2 + (-1) == 1, não é zero
    assert pairs_sum_to_zero([2, -1]) is False


def test_r1_quase_par_com_diferenca_de_um():
    # 5 + (-4) == 1
    assert pairs_sum_to_zero([5, -4, 3]) is False


def test_r1_par_exato_com_valores_pequenos():
    assert pairs_sum_to_zero([1, -1]) is True


# Caminho: ordem dos elementos não importa para o resultado

def test_r1_ordem_negativo_antes_do_positivo():
    assert pairs_sum_to_zero([-6, 6]) is True


def test_r1_ordem_positivo_antes_do_negativo():
    assert pairs_sum_to_zero([6, -6]) is True


# Caminho: somente negativos ou somente positivos nunca somam zero

def test_r1_todos_negativos_retorna_false():
    assert pairs_sum_to_zero([-1, -2, -3, -4]) is False


def test_r1_todos_positivos_retorna_false():
    assert pairs_sum_to_zero([1, 2, 3, 4]) is False


# Valores grandes e pequenos (limites numéricos inteiros)

def test_r1_valores_grandes_com_par():
    assert pairs_sum_to_zero([10**12, -(10**12)]) is True


def test_r1_valores_grandes_sem_par():
    assert pairs_sum_to_zero([10**12, 10**12]) is False


# Lista com muitos elementos, par apenas entre os últimos

def test_r1_lista_longa_par_apenas_no_fim():
    lista = list(range(1, 50)) + [-10]
    # 10 está na lista (range inclui 10) e -10 está no fim
    assert pairs_sum_to_zero(lista) is True


def test_r1_lista_longa_sem_par():
    lista = list(range(1, 50))
    assert pairs_sum_to_zero(lista) is False


# Duplicatas de valores não nulos que não somam zero

def test_r1_duplicatas_positivas_sem_par():
    assert pairs_sum_to_zero([3, 3, 3]) is False


def test_r1_duplicatas_negativas_sem_par():
    assert pairs_sum_to_zero([-3, -3, -3]) is False


# Entradas inválidas: o código não valida tipos, então valores não inteiros
# geram comportamento determinado pela aritmética do Python.

def test_r1_entrada_nao_lista_tupla_com_par_retorna_true():
    # Tupla é iterável e suportada pelo enumerate/len
    assert pairs_sum_to_zero((2, -2)) is True


def test_r1_entrada_nao_lista_tupla_sem_par_retorna_false():
    assert pairs_sum_to_zero((2, 3)) is False


def test_r1_floats_com_par_exato_retorna_true():
    assert pairs_sum_to_zero([1.5, -1.5]) is True


def test_r1_floats_sem_par_exato_retorna_false():
    assert pairs_sum_to_zero([1.5, -1.4]) is False


def test_r1_string_levanta_typeerror_na_soma():
    # Concatenação de str com int não é suportada
    with pytest.raises(TypeError):
        pairs_sum_to_zero(["a", 1])


def test_r1_none_na_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        pairs_sum_to_zero([None, 1])


def test_r1_none_como_entrada_levanta_typeerror():
    # len(None) falha ao ser avaliado no laço interno ou no enumerate
    with pytest.raises(TypeError):
        pairs_sum_to_zero(None)
