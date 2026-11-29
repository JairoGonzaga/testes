"""Testes de regressão para count_nums.

Fixam o comportamento atual (em produção) da função count_nums.
Qualquer mudança futura que altere esse comportamento deve fazer os testes falharem.
"""

import pytest

from alvo import count_nums


# ---------------------------------------------------------------------------
# R1 — Contagem de elementos cuja soma de dígitos (com sinal) é > 0
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_lista_vazia():
    # Exemplo da docstring: lista vazia -> 0
    assert count_nums([]) == 0


def test_r1_exemplo_docstring_negativos_e_positivos_mistos():
    # Exemplo da docstring: [-1, 11, -11] -> 1
    # -1 -> soma -1 (não conta); 11 -> soma 2 (conta); -11 -> -1 + 1 = 0 (não conta)
    assert count_nums([-1, 11, -11]) == 1


def test_r1_exemplo_docstring_todos_positivos():
    # Exemplo da docstring: [1, 1, 2] -> 3
    assert count_nums([1, 1, 2]) == 3


# ---------------------------------------------------------------------------
# R1 — Caminhos de digits_sum: ramo n < 0 (if) e ramo n >= 0 (implícito)
# ---------------------------------------------------------------------------

def test_r1_ramo_negativo_primeiro_digito_negativo_soma_positiva():
    # -123 -> -1 + 2 + 3 = 4 > 0 -> conta
    assert count_nums([-123]) == 1


def test_r1_ramo_negativo_soma_exatamente_zero_nao_conta():
    # -11 -> -1 + 1 = 0 -> não conta (limite de > 0)
    assert count_nums([-11]) == 0


def test_r1_ramo_negativo_soma_negativa_nao_conta():
    # -1 -> -1 -> não conta
    assert count_nums([-1]) == 0


def test_r1_ramo_negativo_soma_um_positivo_conta():
    # -10 -> -1 + 0 = -1 -> não conta; -21 -> -2 + 1 = -1 -> não conta
    # -91 -> -9 + 1 = -8 -> não conta; -119 -> -1 + 1 + 9 = 9 -> conta
    assert count_nums([-119]) == 1


def test_r1_ramo_negativo_primeiro_digito_ganha_do_resto():
    # -20 -> -2 + 0 = -2 -> não conta
    # -29 -> -2 + 9 = 7 -> conta
    assert count_nums([-29]) == 1
    assert count_nums([-20]) == 0


def test_r1_ramo_nao_negativo_zero_nao_conta():
    # 0 -> soma 0 -> não conta (limite de > 0)
    assert count_nums([0]) == 0


def test_r1_ramo_nao_negativo_um_conta():
    # 1 -> soma 1 -> conta (menor valor positivo que passa no filtro)
    assert count_nums([1]) == 1


def test_r1_ramo_nao_negativo_multidigitos_somados():
    # 999 -> 27 -> conta
    assert count_nums([999]) == 1


def test_r1_ramo_nao_negativo_soma_dois_digitos_exatamente_um():
    # 10 -> 1 -> conta (limite inferior do filtro)
    assert count_nums([10]) == 1


# ---------------------------------------------------------------------------
# R1 — Valores-limite nas fronteiras da soma (> 0)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "valor, esperado",
    [
        (0, 0),     # soma 0 -> fora
        (1, 1),     # soma 1 -> dentro
        (-1, 0),    # soma -1 -> fora
        (-2, 0),    # soma -2 -> fora
        (-10, 0),   # soma -1 -> fora
        (-11, 0),   # soma 0 -> fora
        (-12, 1),   # soma 1 -> dentro
        (-100, 0),  # soma -1 -> fora
        (-101, 1),  # soma 0 -> fora? -1+0+1 = 0 -> fora
    ],
)
def test_r1_fronteira_soma_zero_e_um(valor, esperado):
    assert count_nums([valor]) == esperado


# ---------------------------------------------------------------------------
# R1 — Laço / filtro: contagem agregada, ordem e repetição
# ---------------------------------------------------------------------------

def test_r1_lista_sem_elementos_que_passam():
    assert count_nums([0, -1, -11, -10]) == 0


def test_r1_lista_todos_elementos_passam():
    assert count_nums([1, 2, 3, 10, 100]) == 5


def test_r1_elementos_repetidos_sao_contados_cada_um():
    assert count_nums([5, 5, 5]) == 3


def test_r1_ordem_nao_altera_resultado():
    assert count_nums([1, -1, 2]) == count_nums([2, -1, 1]) == 2


def test_r1_lista_de_um_elemento_que_passa():
    assert count_nums([42]) == 1


def test_r1_lista_de_um_elemento_que_nao_passa():
    assert count_nums([-1]) == 0


def test_r1_mistura_completa_com_limites():
    # 0 (fora), 1 (dentro), -1 (fora), 10 (dentro), -11 (fora), -12 (dentro)
    assert count_nums([0, 1, -1, 10, -11, -12]) == 3


# ---------------------------------------------------------------------------
# R1 — Entradas de tipos/valores grandes e casos de borda numéricos
# ---------------------------------------------------------------------------

def test_r1_inteiros_grandes_positivos():
    # 987654321 -> 45 -> conta
    assert count_nums([987654321]) == 1


def test_r1_inteiros_grandes_negativos():
    # -987654321 -> -9 + 8+7+6+5+4+3+2+1 = 36 -> conta
    assert count_nums([-987654321]) == 1


def test_r1_negativo_grande_soma_zero_nao_conta():
    # -1000000001 -> -1 + 0*8 + 1 = 0 -> não conta
    assert count_nums([-1000000001]) == 0


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: propagação de exceção)
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        count_nums(None)


def test_r1_entrada_inteiro_escalar_levanta_typeerror():
    with pytest.raises(TypeError):
        count_nums(5)


def test_r1_elemento_nao_inteiro_levanta_valueerror():
    # str(1.5) -> "1.5" -> int(".") levanta ValueError
    with pytest.raises(ValueError):
        count_nums([1.5])


def test_r1_elemento_string_levanta_typeerror():
    # n < 0 com str levanta TypeError
    with pytest.raises(TypeError):
        count_nums(["12"])
