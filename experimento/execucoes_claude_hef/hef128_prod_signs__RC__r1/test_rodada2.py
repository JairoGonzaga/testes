import pytest
from alvo import prod_signs


# ---------------------------------------------------------------------------
# R1 — Retorna None para lista vazia
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_none():
    assert prod_signs([]) is None


def test_r1_lista_vazia_nao_retorna_zero():
    # Garante que None é distinto de 0 (falsy, mas não None)
    assert prod_signs([]) is not 0
    assert prod_signs([]) != 0


# ---------------------------------------------------------------------------
# R1 — Caminho "if not arr" com entrada não vazia (lado oposto da condição)
# ---------------------------------------------------------------------------

def test_r1_lista_nao_vazia_nao_retorna_none():
    assert prod_signs([1]) is not None


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1():
    assert prod_signs([1, 2, 2, -4]) == -9


def test_r1_exemplo_docstring_2():
    assert prod_signs([0, 1]) == 0


def test_r1_exemplo_docstring_3():
    assert prod_signs([]) is None


# ---------------------------------------------------------------------------
# R1 — Ramo "0 in arr" (verdadeiro): produto zero, soma das magnitudes
# ---------------------------------------------------------------------------

def test_r1_zero_no_inicio_zera_sinal():
    assert prod_signs([0, 5, 3]) == 0


def test_r1_zero_no_meio_zera_sinal():
    assert prod_signs([2, 0, -3]) == 0


def test_r1_zero_no_fim_zera_sinal():
    assert prod_signs([-2, -3, 0]) == 0


def test_r1_apenas_zero_retorna_zero():
    assert prod_signs([0]) == 0


def test_r1_multiplos_zeros_retorna_zero():
    assert prod_signs([0, 0, 0]) == 0


def test_r1_zero_com_negativos_retorna_zero():
    assert prod_signs([0, -1, -2, -3]) == 0


# ---------------------------------------------------------------------------
# R1 — Ramo "0 in arr" (falso): sinal via paridade de negativos
# ---------------------------------------------------------------------------

def test_r1_sem_zero_sem_negativos_sinal_positivo():
    # (-1)**0 = 1 -> soma das magnitudes
    assert prod_signs([1, 2, 3]) == 6


def test_r1_sem_zero_um_negativo_sinal_negativo():
    # (-1)**1 = -1
    assert prod_signs([1, -2, 3]) == -6


def test_r1_sem_zero_dois_negativos_sinal_positivo():
    # (-1)**2 = 1
    assert prod_signs([-1, -2, 3]) == 6


def test_r1_sem_zero_tres_negativos_sinal_negativo():
    # (-1)**3 = -1
    assert prod_signs([-1, -2, -3]) == -6


def test_r1_sem_zero_quatro_negativos_sinal_positivo():
    # (-1)**4 = 1
    assert prod_signs([-1, -2, -3, -4]) == 10


def test_r1_negativo_unico_inverte_soma():
    assert prod_signs([-5]) == -5


def test_r1_positivo_unico():
    assert prod_signs([5]) == 5


def test_r1_negativo_unico_grande():
    assert prod_signs([-100]) == -100


# ---------------------------------------------------------------------------
# R1 — Valores-limite do filtro "x < 0": zero não conta como negativo
# (zero já é tratado antes, mas valida a fronteira 0 vs -1 vs 1)
# ---------------------------------------------------------------------------

def test_r1_limite_menos_um_conta_como_negativo():
    assert prod_signs([-1]) == -1


def test_r1_limite_um_nao_conta_como_negativo():
    assert prod_signs([1]) == 1


def test_r1_limite_entre_negativo_e_zero():
    # -1 é negativo; combinado com 0 o resultado é 0
    assert prod_signs([-1, 0]) == 0


# ---------------------------------------------------------------------------
# R1 — abs(): magnitudes de números de diferentes ordens
# ---------------------------------------------------------------------------

def test_r1_magnitude_com_valores_grandes():
    assert prod_signs([1000, -2000]) == -3000


def test_r1_magnitude_soma_com_sinal_negativo_global():
    assert prod_signs([10, 20, -30]) == -60


# ---------------------------------------------------------------------------
# R1 — Entradas mistas e combinações
# ---------------------------------------------------------------------------

def test_r1_mistura_positivos_negativos_paridade_par():
    assert prod_signs([3, -1, 4, -1, 5]) == 14


def test_r1_mistura_positivos_negativos_paridade_impar():
    assert prod_signs([3, -1, 4, 1, 5]) == -14


def test_r1_lista_com_um_elemento_zero():
    assert prod_signs([0]) == 0


def test_r1_lista_longa_sem_zero_paridade_impar():
    arr = [1, 2, 3, 4, 5, -6]
    assert prod_signs(arr) == -21


def test_r1_lista_longa_sem_zero_paridade_par():
    arr = [1, 2, 3, 4, 5, -6, -7]
    assert prod_signs(arr) == 28


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import prod_signs


def test_r1_zero_com_magnitudes_nao_nulas_retorna_zero_exato():
    # Soma das magnitudes = 5; com zero o resultado deve ser 0, não 5
    assert prod_signs([0, 5]) == 0


def test_r1_zero_com_magnitudes_grandes_retorna_zero_exato():
    assert prod_signs([0, 100, 200]) == 0


def test_r1_zero_com_negativos_e_magnitudes_nao_nulas_retorna_zero_exato():
    # Soma das magnitudes = 6; com zero o resultado deve ser 0
    assert prod_signs([-1, 0, -5]) == 0


def test_r1_zero_no_inicio_com_magnitudes_nao_nulas_retorna_zero_exato():
    assert prod_signs([0, 7, -3, 2]) == 0


def test_r1_zero_no_fim_com_magnitudes_nao_nulas_retorna_zero_exato():
    assert prod_signs([4, -9, 0]) == 0


def test_r1_multiplos_zeros_com_magnitudes_nao_nulas_retorna_zero_exato():
    assert prod_signs([0, 3, 0, -8]) == 0


def test_r1_zero_com_um_unico_elemento_nao_nulo_retorna_zero_exato():
    # Caso em que a soma das magnitudes do restante (ignorando zero) seria 0,
    # mas garante que o retorno é 0 literal e não o produto com 1
    assert prod_signs([0, 1]) == 0


def test_r1_zero_nao_pode_retornar_um_multiplicado_pela_soma():
    # Com a mutação (0 -> 1), o resultado seria 1 * 12 = 12
    assert prod_signs([0, 4, -8]) != 12
    assert prod_signs([0, 4, -8]) == 0


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import prod_signs


def test_r1_zero_produto_anula_soma_com_lista_so_de_zero_e_positivo():
    # Se o literal 0 virasse 1, o resultado seria 1 * 3 = 3
    assert prod_signs([0, 3]) == 0
    assert prod_signs([0, 3]) != 3


def test_r1_zero_produto_anula_soma_com_negativo_e_zero():
    # Se o literal 0 virasse 1, o resultado seria 1 * 9 = 9 (ou -9 com sinal)
    assert prod_signs([0, -9]) == 0
    assert prod_signs([0, -9]) != 9
    assert prod_signs([0, -9]) != -9


def test_r1_zero_produto_anula_soma_com_muitos_elementos():
    arr = [0, 1, 2, 3, -4, 5]
    assert prod_signs(arr) == 0
    assert prod_signs(arr) != 15


def test_r1_zero_produto_nao_depende_da_paridade_de_negativos_par():
    # Dois negativos + zero: resultado deve ser 0, não soma com sinal +
    assert prod_signs([-2, -3, 0]) == 0
    assert prod_signs([-2, -3, 0]) != 5


def test_r1_zero_produto_nao_depende_da_paridade_de_negativos_impar():
    # Um negativo + zero: resultado deve ser 0, não soma com sinal -
    assert prod_signs([-2, 0, 3]) == 0
    assert prod_signs([-2, 0, 3]) != -5


def test_r1_expoente_zero_gera_sinal_positivo_sem_negativos():
    # (-1) ** 0 == 1: o sinal implícito de "nenhum negativo" é +1
    assert prod_signs([7]) == 7
    assert prod_signs([7]) != -7


def test_r1_expoente_um_gera_sinal_negativo_com_um_negativo():
    # (-1) ** 1 == -1
    assert prod_signs([-7]) == -7
    assert prod_signs([-7]) != 7


def test_r1_sinal_nao_zera_quando_nao_ha_zero():
    # Garante que o ramo "else" da expressão condicional é de fato usado
    assert prod_signs([2, 2]) == 4
    assert prod_signs([2, 2]) != 0


def test_r1_sinal_do_produto_com_quatro_negativos_nao_inverte():
    # (-1) ** 4 == 1, mutação do expoente ou do literal de base mudaria o sinal
    assert prod_signs([-1, -1, -1, -1]) == 4
    assert prod_signs([-1, -1, -1, -1]) != -4
