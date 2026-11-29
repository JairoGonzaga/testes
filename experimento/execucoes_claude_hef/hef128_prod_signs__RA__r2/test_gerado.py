import pytest
from alvo import prod_signs


# ---------------------------------------------------------------------------
# R1 — Retorna a soma dos módulos multiplicada pelo produto dos sinais
#      (1, -1 ou 0). Retorna None para lista vazia.
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_sinal_negativo_resultado_negativo():
    # Exemplo da docstring: 1+2+2+4 = 9, produto dos sinais = -1
    assert prod_signs([1, 2, 2, -4]) == -9


def test_r1_exemplo_docstring_zero_resulta_zero():
    assert prod_signs([0, 1]) == 0


def test_r1_exemplo_docstring_lista_vazia_retorna_none():
    assert prod_signs([]) is None


# ---------------------------------------------------------------------------
# R1 — Caminho: `if not arr` (lista vazia vs. não vazia)
# ---------------------------------------------------------------------------

def test_r1_caminho_if_not_arr_verdadeiro_lista_vazia():
    assert prod_signs([]) is None


def test_r1_caminho_if_not_arr_falso_um_elemento():
    assert prod_signs([5]) == 5


def test_r1_caminho_if_not_arr_falso_lista_com_zero_unico():
    # lista não vazia, mesmo contendo apenas zero, não cai no caminho None
    assert prod_signs([0]) == 0


# ---------------------------------------------------------------------------
# R1 — Caminho: `0 in arr` (produto zerado vs. não zerado)
# ---------------------------------------------------------------------------

def test_r1_zero_presente_no_inicio_zera_resultado():
    assert prod_signs([0, 3, -2]) == 0


def test_r1_zero_presente_no_meio_zera_resultado():
    assert prod_signs([2, 0, -3]) == 0


def test_r1_zero_presente_no_fim_zera_resultado():
    assert prod_signs([2, -3, 0]) == 0


def test_r1_multiplos_zeros_zeram_resultado():
    assert prod_signs([0, 0, 4, -1]) == 0


def test_r1_sem_zero_nao_zera_resultado():
    assert prod_signs([1, -1]) == -2


def test_r1_quase_zero_inteiro_nao_conta_como_zero():
    # valor 1 e -1 são os menores módulos não nulos
    assert prod_signs([1]) == 1


# ---------------------------------------------------------------------------
# R1 — Caminho: expoente (-1) ** len(negativos) — número par vs. ímpar de
#      negativos (sinal do produto)
# ---------------------------------------------------------------------------

def test_r1_zero_negativos_produto_positivo():
    assert prod_signs([1, 2, 3]) == 6


def test_r1_um_negativo_produto_negativo():
    assert prod_signs([1, 2, -3]) == -6


def test_r1_dois_negativos_produto_positivo():
    assert prod_signs([1, -2, -3]) == 6


def test_r1_tres_negativos_produto_negativo():
    assert prod_signs([-1, -2, -3]) == -6


def test_r1_quatro_negativos_produto_positivo():
    assert prod_signs([-1, -2, -3, -4]) == 10


def test_r1_apenas_negativos_impar_resultado_negativo():
    assert prod_signs([-7]) == -7


def test_r1_apenas_negativos_par_resultado_positivo():
    assert prod_signs([-7, -7]) == 14


# ---------------------------------------------------------------------------
# R1 — Caminho: filter(lambda x: x < 0) — fronteira em zero
# ---------------------------------------------------------------------------

def test_r1_fronteira_menos_um_conta_como_negativo():
    assert prod_signs([-1]) == -1


def test_r1_fronteira_zero_nao_conta_como_negativo_sem_zerar():
    # zero zera o produto de qualquer forma; garante que o resultado é 0
    assert prod_signs([0, -1]) == 0


def test_r1_fronteira_um_positivo_nao_conta_como_negativo():
    assert prod_signs([1, 1]) == 2


# ---------------------------------------------------------------------------
# R1 — Caminho: sum([abs(i) for i in arr]) — soma de módulos
# ---------------------------------------------------------------------------

def test_r1_soma_modulos_positivos():
    assert prod_signs([1, 2, 3]) == 6


def test_r1_soma_modulos_negativos_com_sinal_produto():
    # módulos: 1+2+3 = 6; produto: -1 (um negativo)
    assert prod_signs([-1, 2, 3]) == -6


def test_r1_soma_modulos_com_grandes_valores():
    assert prod_signs([1000, -2000]) == -3000


# ---------------------------------------------------------------------------
# R1 — Entradas de borda adicionais
# ---------------------------------------------------------------------------

def test_r1_lista_com_todos_zeros_retorna_zero():
    assert prod_signs([0, 0, 0]) == 0


def test_r1_unico_zero_retorna_zero():
    assert prod_signs([0]) == 0


def test_r1_unico_positivo_retorna_valor():
    assert prod_signs([42]) == 42


def test_r1_unico_negativo_retorna_negativo_do_valor():
    assert prod_signs([-42]) == -42


def test_r1_resultado_e_inteiro_para_entrada_inteira():
    resultado = prod_signs([1, -2])
    assert isinstance(resultado, int)
    assert resultado == -3
