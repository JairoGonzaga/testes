import pytest
from alvo import triples_sum_to_zero


# ---------------------------------------------------------------------------
# R1 — Retorna True se existirem três elementos distintos (por posição) que
#      somam zero; False caso contrário.
# ---------------------------------------------------------------------------

# Exemplos da docstring (R1)

def test_r1_docstring_exemplo_1_sem_trio_retorna_false():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_docstring_exemplo_2_com_trio_retorna_true():
    assert triples_sum_to_zero([1, 3, -2, 1]) is True


def test_r1_docstring_exemplo_3_sem_trio_retorna_false():
    assert triples_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_docstring_exemplo_4_com_trio_retorna_true():
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True


def test_r1_docstring_exemplo_5_lista_unitaria_retorna_false():
    assert triples_sum_to_zero([1]) is False


# ---------------------------------------------------------------------------
# Caminhos do código: laços aninhados (i < j < k), comparação == 0 e retornos
# ---------------------------------------------------------------------------

# Caminho: laço external nunca executa (lista vazia) -> retorno False
def test_r1_lista_vazia_retorna_false():
    assert triples_sum_to_zero([]) is False


# Caminho: duas posições apenas -> laço k nunca executa -> False
def test_r1_lista_com_dois_elementos_retorna_false():
    assert triples_sum_to_zero([0, 0]) is False


def test_r1_lista_com_dois_elementos_que_somam_zero_retorna_false():
    assert triples_sum_to_zero([5, -5]) is False


# Caminho: trio na primeira combinação (i=0, j=1, k=2) -> True imediato
def test_r1_trio_nas_primeiras_posicoes_retorna_true():
    assert triples_sum_to_zero([1, 2, -3]) is True


# Caminho: trio apenas no final da lista
def test_r1_trio_nas_ultimas_posicoes_retorna_true():
    assert triples_sum_to_zero([4, 7, 9, 1, 2, -3]) is True


# Caminho: trio no meio da lista


# Caminho: elementos repetidos por valor mas posições distintas -> True
def test_r1_zeros_em_posicoes_distintas_retorna_true():
    assert triples_sum_to_zero([0, 0, 0]) is True


def test_r1_zeros_com_mais_elementos_retorna_true():
    assert triples_sum_to_zero([0, 0, 0, 0]) is True


def test_r1_valor_repetido_em_posicoes_distintas_retorna_true():
    # 3 + 3 + (-6) = 0 com posições distintas
    assert triples_sum_to_zero([3, 3, -6]) is True


# Caminho: mesmo elemento não pode ser usado duas vezes
# (não há trio válido: 1+1+1 não ocorre, lista só tem um 0)
def test_r1_mesmo_elemento_nao_conta_duas_vezes_retorna_false():
    assert triples_sum_to_zero([0, 1, 2]) is False


def test_r1_um_zero_sozinho_com_pares_nao_somam_zero_retorna_false():
    assert triples_sum_to_zero([0, 1, 1]) is False


# Caminho: soma próxima de zero mas não exatamente zero (limite inferior)
def test_r1_soma_igual_a_menos_um_retorna_false():
    assert triples_sum_to_zero([1, 2, -4]) is False


def test_r1_soma_igual_a_um_retorna_false():
    assert triples_sum_to_zero([1, 2, -2]) is False


# Limite da comparação == 0: soma exatamente zero de um lado, +1/-1 do outro
def test_r1_soma_exatamente_zero_retorna_true():
    assert triples_sum_to_zero([-1, -2, 3]) is True


def test_r1_soma_um_acima_de_zero_retorna_false():
    assert triples_sum_to_zero([-1, -2, 4]) is False


def test_r1_soma_um_abaixo_de_zero_retorna_false():
    assert triples_sum_to_zero([-1, -2, 2]) is False


# Ordem dos elementos não altera o resultado
def test_r1_ordem_dos_elementos_nao_altera_resultado_true():
    assert triples_sum_to_zero([-3, 2, 1]) is True
    assert triples_sum_to_zero([2, 1, -3]) is True


def test_r1_ordem_dos_elementos_nao_altera_resultado_false():
    assert triples_sum_to_zero([3, 2, 1]) is False
    assert triples_sum_to_zero([1, 2, 3]) is False


# Números negativos apenas -> soma nunca zero (exceto zeros)
def test_r1_apenas_negativos_retorna_false():
    assert triples_sum_to_zero([-1, -2, -3]) is False


# Apenas positivos -> soma nunca zero
def test_r1_apenas_positivos_retorna_false():
    assert triples_sum_to_zero([1, 2, 3, 4, 5]) is False


# Trio válido com lista maior (múltiplas combinações não-válidas antes)
def test_r1_trio_valido_apos_combinacoes_invalidas_retorna_true():
    assert triples_sum_to_zero([1, 1, 1, 1, 5, -5, 0]) is True


# Grandes valores inteiros
def test_r1_inteiros_grandes_com_trio_retorna_true():
    assert triples_sum_to_zero([10**12, -10**12, 0]) is True


def test_r1_inteiros_grandes_sem_trio_retorna_false():
    assert triples_sum_to_zero([10**12, 10**12, 10**12]) is False


# ---------------------------------------------------------------------------
# Entradas inválidas: o código atual não valida tipo nem conteúdo.
# Fixa o comportamento atual (tipos numéricos mistos funcionam; tipos não
# numéricos levantam TypeError vindo da própria soma).
# ---------------------------------------------------------------------------

def test_r1_floats_com_trio_que_soma_zero_retorna_true():
    assert triples_sum_to_zero([1.5, 2.5, -4.0]) is True


def test_r1_floats_sem_trio_retorna_false():
    assert triples_sum_to_zero([1.5, 2.0, 3.0]) is False


def test_r1_tupla_como_entrada_funciona_retorna_true():
    assert triples_sum_to_zero((1, 2, -3)) is True


def test_r1_tupla_como_entrada_funciona_retorna_false():
    assert triples_sum_to_zero((1, 2, 3)) is False


def test_r1_lista_com_string_levanta_typeerror():
    with pytest.raises(TypeError):
        triples_sum_to_zero([1, "2", -3])


def test_r1_lista_com_none_levanta_typeerror():
    with pytest.raises(TypeError):
        triples_sum_to_zero([1, None, 2])


def test_r1_none_como_entrada_levanta_typeerror():
    with pytest.raises(TypeError):
        triples_sum_to_zero(None)


def test_r1_inteiro_como_entrada_levanta_typeerror():
    with pytest.raises(TypeError):
        triples_sum_to_zero(5)
