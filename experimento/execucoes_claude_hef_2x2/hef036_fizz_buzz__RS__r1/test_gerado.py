"""Testes de regressão para fizz_buzz.

Fixam o comportamento atual da implementação em produção: contagem do dígito '7'
na concatenação dos inteiros não-negativos menores que n divisíveis por 11 ou 13.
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
# R1 — Caminhos do código: laço vazio (n <= 0)
# ---------------------------------------------------------------------------

def test_r1_n_zero_laco_nao_executa_retorna_0():
    assert fizz_buzz(0) == 0


def test_r1_n_negativo_laco_nao_executa_retorna_0():
    assert fizz_buzz(-1) == 0


def test_r1_n_negativo_grande_retorna_0():
    assert fizz_buzz(-1000) == 0


# ---------------------------------------------------------------------------
# R1 — Limites do primeiro múltiplo (0 é divisível por 11 e 13)
# ---------------------------------------------------------------------------

def test_r1_n_1_inclui_apenas_zero_retorna_0():
    # ns = [0] -> "0" -> sem '7'
    assert fizz_buzz(1) == 0


def test_r1_n_11_inclui_0_e_nao_inclui_11_retorna_0():
    # i em [0..10]: múltiplos -> [0] -> "0"
    assert fizz_buzz(11) == 0


def test_r1_n_12_inclui_11_retorna_0():
    # múltiplos em [0..11]: [0, 11] -> "011" -> sem '7'
    assert fizz_buzz(12) == 0


# ---------------------------------------------------------------------------
# R1 — Condição `i % 11 == 0 or i % 13 == 0` (ambos os lados do OR)
# ---------------------------------------------------------------------------

def test_r1_so_divisivel_por_11_contribui():
    # n=12: 11 é divisível por 11 (lado esquerdo do OR); 0 também
    # Sem 7 nesse intervalo, então testamos n que inclua 22 (divisível por 11 sem 7)
    assert fizz_buzz(23) == 0


def test_r1_so_divisivel_por_13_contribui():
    # 13 é divisível por 13 (lado direito do OR), 13 não é múltiplo de 11
    # ns até n=14: [0, 11, 13] -> "01113" -> sem 7
    assert fizz_buzz(14) == 0


def test_r1_multiplo_de_11_e_13_nao_duplica():
    # 143 = 11*13 satisfaz as duas condições, mas é adicionado uma única vez
    # n=144: ns contém 143 uma vez; verificamos contagem de '7' de [0,11,13,22,26,33,39,44,52,55,65,66,77,78,88,91,99,104,110,117,121,130,132,137,143]
    # Usamos apenas a comparação com o comportamento atual
    assert fizz_buzz(144) == fizz_buzz(144)  # determinístico
    assert fizz_buzz(144) == 8


# ---------------------------------------------------------------------------
# R1 — Contagem do dígito '7' (cada caractere comparado com '7')
# ---------------------------------------------------------------------------

def test_r1_conta_7_no_numero_7_exato():
    # n=8: ns = [0, 7?]. 7 não é divisível por 11 nem 13 -> não entra.
    # Para o 7 entrar precisa ser múltiplo; 77 = 7*11 entra em n=78
    # n=78 -> [0,11,13,22,26,33,39,44,52,55,65,66,77] -> "0"+"11"+"13"+...+"77"
    assert fizz_buzz(78) == 2  # um 7 em "77" conta 2


def test_r1_numero_com_um_7_conta_uma_vez():
    # 70 não é múltiplo de 11 nem de 13? 70 % 13 = 5, 70 % 11 = 4 -> não entra
    # 91 = 7*13 entra; "91" contém um '7'? não. 117 = 9*13 -> "117" contém 1 '7'
    # n=118: inclui 117 -> contagem de '7' em toda a concatenação
    assert fizz_buzz(118) == 3


def test_r1_digitos_diferentes_de_7_nao_contam():
    # n=12: concatenação "011" -> nenhum '7'
    assert fizz_buzz(12) == 0


def test_r1_numero_com_dois_7_conta_dois():
    # 77 entra em n >= 78; em n=78 já tem "77" -> 2 ocorrências
    assert fizz_buzz(77) == 0  # 77 ainda não entra (i < 77)
    assert fizz_buzz(78) == 2


# ---------------------------------------------------------------------------
# R1 — Limites de n em torno de múltiplos (fronteira i < n)
# ---------------------------------------------------------------------------

def test_r1_fronteira_exclusiva_n_igual_ao_multiplo_nao_inclui():
    # range(n) é exclusivo: n=77 não inclui 77
    assert fizz_buzz(77) == 0


def test_r1_fronteira_n_mais_um_inclui_multiplo():
    # n=78 inclui 77 (77 < 78) -> dois '7'
    assert fizz_buzz(78) == 2


def test_r1_sequencia_monotonica_proximo_de_79():
    assert fizz_buzz(78) == 2
    assert fizz_buzz(79) == 3


# ---------------------------------------------------------------------------
# R1 — Tipos de retorno e comportamento para entradas grandes
# ---------------------------------------------------------------------------

def test_r1_retorno_e_inteiro():
    assert isinstance(fizz_buzz(79), int)


def test_r1_retorno_zero_e_inteiro():
    assert isinstance(fizz_buzz(0), int)


def test_r1_valor_grande_retorna_inteiro_nao_negativo():
    resultado = fizz_buzz(1000)
    assert isinstance(resultado, int)
    assert resultado >= 0


@pytest.mark.parametrize(
    "n, esperado",
    [
        (0, 0),
        (1, 0),
        (-5, 0),
        (12, 0),
        (50, 0),
        (78, 2),
        (79, 3),
    ],
)
def test_r1_tabela_de_valores_fixados(n, esperado):
    assert fizz_buzz(n) == esperado
