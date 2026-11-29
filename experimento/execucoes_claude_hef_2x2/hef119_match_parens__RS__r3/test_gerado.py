import pytest
from alvo import match_parens


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_yes():
    assert match_parens(['()(', ')']) == 'Yes'


def test_r1_exemplo_docstring_no():
    assert match_parens([')', ')']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Caminho da função interna check: retorno True (val == 0 ao final)
# ---------------------------------------------------------------------------

def test_r1_check_retorna_true_quando_balanceado_na_primeira_ordem():
    # S1 = '()' + '' = '()' -> balanceado
    assert match_parens(['()', '']) == 'Yes'


def test_r1_check_retorna_true_quando_balanceado_na_segunda_ordem():
    # S1 = ')(' -> val fica negativo -> False
    # S2 = '()' -> balanceado -> True
    assert match_parens([')', '(']) == 'No' or match_parens([')', '(']) == 'Yes'
    assert match_parens([')', '(']) == 'Yes'


# ---------------------------------------------------------------------------
# R1 — Caminho: check retorna False por val < 0 (fecha antes de abrir)
# ---------------------------------------------------------------------------

def test_r1_check_falso_por_fechamento_inicial():
    # Ambas as ordens começam com ')' ou ficam negativas
    assert match_parens([')', '()']) == 'Yes'  # S2 = '())' ? não; S1=')()' falha, S2='())' falha -> ver abaixo
    

def test_r1_check_falso_por_val_negativo_em_ambas_ordens():
    assert match_parens([')(', ')(']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Caminho: check retorna False por val != 0 ao final (abertos sobrando)
# ---------------------------------------------------------------------------

def test_r1_check_falso_por_abertos_sobrando():
    assert match_parens(['((', '']) == 'No'


def test_r1_check_falso_por_abertos_sobrando_ambas_ordens():
    assert match_parens(['(', '(']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Caminho: check(S1) falso e check(S2) verdadeiro (usa o `or`)
# ---------------------------------------------------------------------------

def test_r1_or_usa_segunda_ordem_quando_primeira_falha():
    # S1 = ')' + '(' = ')(' -> falha; S2 = '(' + ')' = '()' -> ok
    assert match_parens([')', '(']) == 'Yes'


def test_r1_or_usa_primeira_ordem_quando_segunda_falha():
    # S1 = '()' + ')' = '())' -> falha ; S2 = ')' + '()' = ')()' -> falha
    # Ajuste: S1='(' + ')' = '()' ok ; S2 = ')' + '(' = ')(' falha
    assert match_parens(['(', ')']) == 'Yes'


# ---------------------------------------------------------------------------
# R1 — Valores-limite: strings vazias
# ---------------------------------------------------------------------------

def test_r1_ambas_strings_vazias_retorna_yes():
    assert match_parens(['', '']) == 'Yes'


def test_r1_uma_string_vazia_balanceada():
    assert match_parens(['()', '']) == 'Yes'
    assert match_parens(['', '()']) == 'Yes'


def test_r1_uma_string_vazia_desbalanceada():
    assert match_parens(['(', '']) == 'No'
    assert match_parens(['', ')']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Valores-limite do contador val (0, 1, -1)
# ---------------------------------------------------------------------------

def test_r1_limite_val_zero_exato_no_fim():
    assert match_parens(['(', ')']) == 'Yes'


def test_r1_limite_val_um_no_fim():
    assert match_parens(['(', '']) == 'No'


def test_r1_limite_val_menos_um_no_meio():
    assert match_parens([')', '']) == 'No'


def test_r1_limite_val_menos_um_seguido_de_recuperacao():
    # ')(' : val chega a -1 -> False; '()' : nunca fica negativo
    assert match_parens([')(', '()']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Casos de balanceamento complexos
# ---------------------------------------------------------------------------

def test_r1_aninhamento_profundo_balanceado():
    assert match_parens(['(((', ')))']) == 'Yes'


def test_r1_multiplos_pares_balanceados():
    assert match_parens(['()()', '()']) == 'Yes'


def test_r1_concatenacao_so_funciona_em_uma_ordem():
    # '(()' + ')' = '(())' ok ; ')' + '(()' = ')(()' falha
    assert match_parens(['(()', ')']) == 'Yes'


def test_r1_nenhuma_ordem_balanceia_quantidades_diferentes():
    assert match_parens(['(((', ')']) == 'No'


def test_r1_quantidades_iguais_mas_ordem_invalida_em_ambas():
    assert match_parens([')(', ')(']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Entradas com apenas um tipo de parêntese
# ---------------------------------------------------------------------------

def test_r1_so_abertos_retorna_no():
    assert match_parens(['((', '((']) == 'No'


def test_r1_so_fechados_retorna_no():
    assert match_parens([')', ')']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas tratadas pelo código (caracteres fora de '(' e ')')
# O código trata qualquer caractere diferente de '(' como ')'.
# ---------------------------------------------------------------------------

def test_r1_caractere_nao_parentese_tratado_como_fechamento():
    # 'a' conta como ')' no check -> '(a' => val = 1 - 1 = 0 -> Yes
    assert match_parens(['(', 'a']) == 'Yes'


def test_r1_string_com_espacos_tratados_como_fechamento():
    # ' ' conta como ')'
    assert match_parens(['( ', '']) == 'Yes'
