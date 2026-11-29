import pytest
from alvo import double_the_difference


# ---------------------------------------------------------------------------
# R1 — Soma dos quadrados dos números ÍMPARES, ignorando negativos e não-inteiros
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_mistura_pares_e_impares():
    # 1**2 + 3**2 = 10; 2 e 0 são pares e ignorados
    assert double_the_difference([1, 3, 2, 0]) == 10


def test_r1_exemplo_docstring_apenas_negativos_e_zero():
    assert double_the_difference([-1, -2, 0]) == 0


def test_r1_exemplo_docstring_positivo_impar_com_negativo_par():
    # 9**2 = 81; -2 é negativo e par
    assert double_the_difference([9, -2]) == 81


def test_r1_exemplo_docstring_apenas_zero():
    assert double_the_difference([0]) == 0


# ---------------------------------------------------------------------------
# R1 — Lista vazia
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    assert double_the_difference([]) == 0


# ---------------------------------------------------------------------------
# R1 — Condição `i > 0` (fronteira em zero e negativos)
# ---------------------------------------------------------------------------

def test_r1_fronteira_zero_e_ignorado_mesmo_sendo_impar_ausente():
    # 0 é par, logo ignorado por ambas as razões; garante que o zero não contribui
    assert double_the_difference([0, 0, 0]) == 0


def test_r1_fronteira_menos_um_negativo_impar_ignorado():
    # -1 é ímpar mas negativo: deve ser ignorado
    assert double_the_difference([-1]) == 0


def test_r1_fronteira_um_positivo_impar_contribui():
    # 1 é o menor positivo ímpar: 1**2 = 1
    assert double_the_difference([1]) == 1


def test_r1_negativo_impar_ignorado_positivo_impar_considerado():
    assert double_the_difference([-3, 3]) == 9


def test_r1_negativos_impares_grandes_ignorados():
    assert double_the_difference([-5, -7, -99]) == 0


# ---------------------------------------------------------------------------
# R1 — Condição `i % 2 != 0` (ímpar vs. par)
# ---------------------------------------------------------------------------

def test_r1_apenas_par_positivo_retorna_zero():
    assert double_the_difference([2, 4, 6, 8]) == 0


def test_r1_par_positivo_ignorado_impar_positivo_considerado():
    # 2 ignorado; 3**2 = 9
    assert double_the_difference([2, 3]) == 9


def test_r1_impar_positivo_unico_elemento():
    assert double_the_difference([7]) == 49


def test_r1_fronteira_par_dois_ignorado():
    assert double_the_difference([2]) == 0


def test_r1_fronteira_impar_tres_considerado():
    assert double_the_difference([3]) == 9


# ---------------------------------------------------------------------------
# R1 — Condição `"." not in str(i)` (não-inteiros)
# ---------------------------------------------------------------------------

def test_r1_float_inteiro_positivo_impar_ignorado_por_representacao():
    # 3.0 é ímpar em valor, mas str(3.0) == "3.0" contém "." -> ignorado
    assert double_the_difference([3.0]) == 0


def test_r1_float_nao_inteiro_ignorado():
    assert double_the_difference([1.5, 2.5]) == 0


def test_r1_float_misto_so_inteiros_impares_contam():
    # 1 e 3 contam (1 + 9 = 10); 1.0, 3.0 e 2.5 são ignorados pelo ponto
    assert double_the_difference([1, 3, 1.0, 3.0, 2.5]) == 10


def test_r1_float_par_ignorado():
    assert double_the_difference([4.0]) == 0


def test_r1_float_positivo_pequeno_ignorado():
    assert double_the_difference([0.5]) == 0


def test_r1_float_nao_inteiro_sem_contribuicao_mesmo_com_quadrado_impar():
    # 1.1 ignorado; nenhum inteiro ímpar positivo -> 0
    assert double_the_difference([1.1, 2.2]) == 0


# ---------------------------------------------------------------------------
# R1 — Combinação de todas as condições (laço + filtro + soma)
# ---------------------------------------------------------------------------

def test_r1_mistura_completa_todas_as_condicoes():
    # 1 -> 1 (ok); -1 (neg) ignorado; 2 (par) ignorado; 3 -> 9 (ok);
    # 4.0 (float) ignorado; 5.5 ignorado; 0 ignorado; 7 -> 49 (ok)
    # total = 1 + 9 + 49 = 59
    assert double_the_difference([1, -1, 2, 3, 4.0, 5.5, 0, 7]) == 59


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert double_the_difference([7, 3, 1]) == double_the_difference([1, 3, 7]) == 59


def test_r1_elementos_repetidos_sao_somados():
    # 3 aparece duas vezes: 9 + 9 = 18
    assert double_the_difference([3, 3]) == 18


def test_r1_valor_grande_impar_quadrado_correto():
    assert double_the_difference([101]) == 101 ** 2


def test_r1_soma_grande_lista_de_impares():
    # soma dos quadrados dos 10 primeiros ímpares positivos: 1+9+25+...+361 = 1330
    impares = list(range(1, 21, 2))
    assert double_the_difference(impares) == 1330


# ---- testes adicionais (rodada 1) ----
# Nenhum teste adicional: a mutação `i > 0` -> `i >= 0` é equivalente ao
# original. O zero é sempre rejeitado pelo filtro de paridade (0 % 2 == 0,
# inclusive para 0.0), logo a inclusão ou exclusão do zero não altera a soma.


# ---- testes adicionais (rodada 2) ----
# Nenhum teste adicional: a mutação `i > 0` -> `i >= 0` (linha 15) é
# equivalente ao original. O zero é sempre rejeitado pelo filtro de paridade
# (0 % 2 == 0, inclusive para 0.0), então incluí-lo ou não na soma não muda o
# resultado.
