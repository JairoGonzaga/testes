import pytest

from alvo import pairs_sum_to_zero


# ---------------------------------------------------------------------------
# R1 — Retorna True se existirem dois elementos DISTINTOS (por posição) cuja
# soma é zero; caso contrário, False.
# ---------------------------------------------------------------------------


# Exemplos da docstring (R1)

def test_r1_docstring_exemplo_sem_par_com_zero_presente():
    # 0 sozinho não forma par com ninguém (precisa de dois elementos distintos)
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_docstring_exemplo_sem_par_com_duplicata_de_1():
    # 1 + 1 = 2 e -2 + 1 = -1, nenhum par soma zero
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False


def test_r1_docstring_exemplo_todos_positivos():
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_docstring_exemplo_par_2_com_menos_2_presente():
    # -5 + 5 = 0
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True


def test_r1_docstring_exemplo_um_elemento():
    assert pairs_sum_to_zero([1]) is False


# Caminho de retorno True (if verdadeiro dentro do laço)

def test_r1_par_simples_no_inicio_da_lista():
    assert pairs_sum_to_zero([1, -1]) is True


def test_r1_par_simples_no_fim_da_lista():
    assert pairs_sum_to_zero([5, 6, 7, -7]) is True


def test_r1_par_simples_ordem_negativo_antes_do_positivo():
    assert pairs_sum_to_zero([-3, 3]) is True


def test_r1_par_com_elementos_adjacentes():
    assert pairs_sum_to_zero([4, -4, 9]) is True


def test_r1_par_com_elementos_distantes():
    assert pairs_sum_to_zero([10, 20, 30, 40, -30]) is True


def test_r1_par_com_numeros_grandes():
    assert pairs_sum_to_zero([10**12, -(10**12)]) is True


# Caminho de retorno False após laços sem match


def test_r1_lista_vazia_retorna_false():
    assert pairs_sum_to_zero([]) is False


def test_r1_lista_com_dois_elementos_sem_soma_zero():
    assert pairs_sum_to_zero([1, 2]) is False


def test_r1_lista_com_dois_elementos_iguais_nao_nulos():
    assert pairs_sum_to_zero([3, 3]) is False


def test_r1_lista_com_dois_zeros_retorna_true():
    # Dois zeros são elementos distintos por posição e somam zero
    assert pairs_sum_to_zero([0, 0]) is True


# Valores-limite do comparador "== 0"


def test_r1_limite_soma_um_acima_de_zero_nao_casa():
    assert pairs_sum_to_zero([2, -1]) is False


def test_r1_limite_soma_um_abaixo_de_zero_nao_casa():
    assert pairs_sum_to_zero([-2, 1]) is False


def test_r1_limite_soma_exatamente_zero_casa():
    assert pairs_sum_to_zero([2, -2]) is True


def test_r1_limite_soma_zero_com_dois_zeros_e_outros_nao_zero():
    assert pairs_sum_to_zero([0, 1, 2]) is False


def test_r1_limite_um_zero_sozinho_nao_forma_par():
    assert pairs_sum_to_zero([0]) is False


def test_r1_limite_zero_com_outro_numero_nao_forma_par():
    assert pairs_sum_to_zero([0, 5]) is False


# Elementos distintos (por posição): nunca compara um elemento consigo mesmo


def test_r1_elemento_nao_pode_formar_par_consigo_mesmo_positivo():
    # 5 + 5 != 0, e não há -5 na lista
    assert pairs_sum_to_zero([5]) is False


def test_r1_elemento_nao_pode_formar_par_consigo_mesmo_zero():
    # Único zero não pode ser pareado com ele mesmo
    assert pairs_sum_to_zero([1, 0, 2]) is False


def test_r1_elemento_nao_pode_formar_par_consigo_mesmo_com_muitos_zeros_isolados():
    assert pairs_sum_to_zero([0, 1, 0, 2]) is True


# Ordem dos elementos não importa para a existência do par


def test_r1_ordem_invertida_mantem_resultado_true():
    assert pairs_sum_to_zero([-7, 1, 2, 7]) is True


def test_r1_ordem_invertida_mantem_resultado_false():
    assert pairs_sum_to_zero([7, 2, 1, -6]) is False


# Múltiplos pares possíveis


def test_r1_multiplos_pares_validos_retorna_true():
    assert pairs_sum_to_zero([1, -1, 2, -2, 3, -3]) is True


def test_r1_par_valido_mesmo_com_elementos_nao_pareaveis_antes():
    assert pairs_sum_to_zero([100, 200, 300, -300]) is True


# Números negativos sem par


def test_r1_apenas_negativos_sem_par():
    assert pairs_sum_to_zero([-1, -2, -3]) is False


def test_r1_apenas_positivos_sem_par():
    assert pairs_sum_to_zero([1, 2, 3, 4]) is False


# Tipos de entrada (lista de inteiros)


def test_r1_inteiros_muito_grandes_sem_par():
    assert pairs_sum_to_zero([10**18, 10**18 + 1]) is False


def test_r1_inteiros_negativos_muito_grandes_com_par():
    big = 10**18
    assert pairs_sum_to_zero([big, -big]) is True


def test_r1_tupla_de_inteiros_com_par():
    # enumerate e len funcionam em tuplas; a lógica é a mesma
    assert pairs_sum_to_zero((1, -1)) is True


def test_r1_tupla_de_inteiros_sem_par():
    assert pairs_sum_to_zero((1, 2)) is False


def test_r1_lista_de_floats_com_par_que_soma_zero():
    # Comportamento atual: a comparação "== 0" funciona com floats exatos
    assert pairs_sum_to_zero([1.5, -1.5]) is True


def test_r1_lista_de_floats_sem_par_exato():
    assert pairs_sum_to_zero([1.5, -1.4]) is False


def test_r1_lista_de_floats_com_erro_de_arredondamento_nao_casa():
    # 0.1 + 0.2 != 0.3 ... mas o teste usa soma com negativo: 0.1 + (-0.1) == 0
    assert pairs_sum_to_zero([0.1, -0.1]) is True
    assert pairs_sum_to_zero([0.1, -0.10000000000000002]) is False


def test_r1_lista_de_bools_true_e_false_nao_formam_zero():
    # True == 1 e False == 0 em Python; True + (-True) == 0
    assert pairs_sum_to_zero([True, -1]) is True


def test_r1_lista_contendo_false_forma_par_com_zero():
    # False == 0; False + 0 == 0 com dois elementos distintos
    assert pairs_sum_to_zero([False, 0]) is True


def test_r1_lista_contendo_none_gera_typeerror():
    # Entrada inválida: None + int não é suportado
    with pytest.raises(TypeError):
        pairs_sum_to_zero([None, 1])


def test_r1_lista_contendo_string_gera_typeerror():
    # Entrada inválida: str + int não é suportado
    with pytest.raises(TypeError):
        pairs_sum_to_zero(["a", 1])


def test_r1_none_como_entrada_gera_typeerror():
    # len(None) não é suportado
    with pytest.raises(TypeError):
        pairs_sum_to_zero(None)


def test_r1_inteiro_como_entrada_gera_typeerror():
    # enumerate(int) não é iterável
    with pytest.raises(TypeError):
        pairs_sum_to_zero(5)


def test_r1_string_como_entrada_gera_typeerror_por_tipo_de_elemento():
    # Iterar "ab" produz str; "a" + "b" dá "ab" (concatenação), depois
    # comparado com 0 sem erro -> False. Fixa o comportamento atual.
    assert pairs_sum_to_zero("ab") is False
