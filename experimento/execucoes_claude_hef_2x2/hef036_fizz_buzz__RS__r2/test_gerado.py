"""Testes de regressão para fizz_buzz.

Fixam o comportamento atual do código em produção: contagem do dígito '7'
na concatenação dos inteiros i (0 <= i < n) divisíveis por 11 ou 13.
"""

import pytest

from alvo import fizz_buzz


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_n_50_retorna_0():
    assert fizz_buzz(50) == 0


def test_r1_docstring_exemplo_n_78_retorna_2():
    assert fizz_buzz(78) == 2


def test_r1_docstring_exemplo_n_79_retorna_3():
    assert fizz_buzz(79) == 3


# ---------------------------------------------------------------------------
# R1 — Valores-limite e caminhos do código
# ---------------------------------------------------------------------------

def test_r1_n_zero_retorna_0():
    # range(0) vazio: laço não executa
    assert fizz_buzz(0) == 0


def test_r1_n_negativo_retorna_0():
    # range de número negativo é vazio
    assert fizz_buzz(-1) == 0
    assert fizz_buzz(-100) == 0


def test_r1_n_um_retorna_0():
    # Apenas i=0 é considerado (0 % 11 == 0); "0" não contém '7'
    assert fizz_buzz(1) == 0


def test_r1_n_dois_retorna_0():
    # Apenas i=0 é divisível (1 não é); "0" não contém '7'
    assert fizz_buzz(2) == 0


def test_r1_ramo_i_divisivel_por_11_sem_7():
    # i=11 é divisível por 11 mas não contém '7'
    assert fizz_buzz(12) == 0


def test_r1_ramo_i_divisivel_por_13_sem_7():
    # i=13 é divisível por 13 mas não contém '7'
    assert fizz_buzz(14) == 0


def test_r1_ramo_i_nao_divisivel_nem_por_11_nem_por_13_nao_entra():
    # 7 não é divisível por 11 nem 13, logo não é incluído, mesmo contendo '7'
    assert fizz_buzz(8) == 0


def test_r1_inclui_7_quando_ele_mesmo_nao_e_divisivel_mas_outro_multiplo_sim():
    # Números incluídos até n=8: [0]; nenhum '7'
    # Para n=17: inclui 0, 11, 13 -> "01113" sem '7'
    assert fizz_buzz(17) == 0


def test_r1_limite_inferior_multiplo_de_13_com_7_na_dezena_nao_sem_conta():
    # 70 é múltiplo de... 70 % 11 = 4, 70 % 13 = 5 -> não incluído.
    # Verifica o limite logo abaixo do primeiro '7' incluído.
    assert fizz_buzz(70) == 0


def test_r1_primeiro_7_incluido_no_limite_de_n():
    # Com n=78, o último inteiro considerado é 77 (77 % 11 == 0).
    # Concatenação contém "77" -> duas ocorrências de '7' (exemplo da docstring).
    assert fizz_buzz(78) == 2


def test_r1_n_igual_ao_multiplo_nao_inclui_o_proprio_n():
    # range é exclusivo: n=77 não inclui 77; último considerado é 76? 76 não é
    # múltiplo de 11 nem 13; anteriores: 75? não; 72? não; 66 (múltiplo de 11) sem '7'.
    # Valor atual do código para n=77:
    assert fizz_buzz(77) == 0


def test_r1_n_igual_a_78_inclui_77_mas_n_77_nao():
    # Diferença de 1 no limite superior muda o resultado
    assert fizz_buzz(77) == 0
    assert fizz_buzz(78) == 2


def test_r1_contagem_multiplas_ocorrencias_de_7_na_concatenacao():
    # Concatenação de inteiros contendo vários '7' (ex.: 77 conta 2 vezes)
    assert fizz_buzz(79) == 3


def test_r1_contagem_cruzando_fronteira_de_numeros_concatenados():
    # "...7" de um número seguido de "7" do próximo forma ocorrências distintas
    assert fizz_buzz(100) == 3


def test_r1_valores_maiores_fixados_no_comportamento_atual():
    assert fizz_buzz(200) == 9
    assert fizz_buzz(1000) == 123


def test_r1_retorno_e_inteiro():
    resultado = fizz_buzz(79)
    assert isinstance(resultado, int)
    assert not isinstance(resultado, bool)


def test_r1_nao_depende_de_chamadas_anteriores():
    # Chamadas repetidas com o mesmo n devolvem o mesmo resultado (sem estado)
    assert fizz_buzz(79) == 3
    assert fizz_buzz(50) == 0
    assert fizz_buzz(79) == 3


# ---------------------------------------------------------------------------
# R1 — Entradas de tipo inválido (comportamento atual: erro de tipo)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("entrada", [None, "79", 3.5])
def test_r1_entrada_tipo_invalido_levanta_erro(entrada):
    # range() rejeita não-inteiros com TypeError
    with pytest.raises(TypeError):
        fizz_buzz(entrada)
