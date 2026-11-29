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
# R1 — Caminho check(): retorno False quando val < 0 (fechamento sem abertura)
# ---------------------------------------------------------------------------

def test_r1_check_retorna_false_quando_val_negativo_no_primeiro_caractere():
    # S1 = ')(' e S2 = '()' -> S2 é balanceada, então 'Yes' é o esperado.
    # Aqui forçamos que apenas um dos dois caminhos seja válido.
    assert match_parens([')', '(']) == 'Yes'


def test_r1_check_retorna_false_quando_val_negativo_no_meio():
    # ')(' + '(' = ')((' ; '(' + ')(' = '()(' -> nenhuma balanceada
    assert match_parens([')(', '(']) == 'No'


def test_r1_check_retorna_false_quando_val_negativo_com_mais_fechamentos():
    assert match_parens([')', ')(']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Caminho check(): retorno False quando val != 0 ao final (sobra abertura)
# ---------------------------------------------------------------------------

def test_r1_check_retorna_false_quando_sobra_abertura():
    # '((' + ')' = '(()' ; ')' + '((' = ')((' -> nenhuma balanceada
    assert match_parens(['((', ')']) == 'No'


def test_r1_check_retorna_false_quando_sobra_abertura_simples():
    # '(' + '(' = '((' ; nunca fecha
    assert match_parens(['(', '(']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Caminho check(): retorno True (balanceada, val == 0 ao final)
# ---------------------------------------------------------------------------

def test_r1_check_retorna_true_com_concatenacao_s1():
    # S1 = '()' + '()' = '()()' balanceada
    assert match_parens(['()', '()']) == 'Yes'


def test_r1_check_retorna_true_com_concatenacao_s2():
    # S1 = ')(' + '()' = ')(()' inválida; S2 = '()' + ')(' = '()()(' ... ajustado:
    # ['(', ')'] -> S1 = '()' balanceada
    assert match_parens(['(', ')']) == 'Yes'


def test_r1_ordem_s2_e_a_unica_valida():
    # S1 = ')(' + '(' ... usamos lst onde só lst[1]+lst[0] é balanceada
    # lst = [')', '()'] -> S1 = ')()' inválida ; S2 = '())' ... fixado:
    # S2 = lst[1] + lst[0] = '()' + ')' = '())' -> inválida também.
    # Caso válido apenas pela ordem S2: lst = ['(', '()' + ')'] não aplicável.
    # Usamos lst = ['())', '('] -> S1 = '())(' inválida ; S2 = '(())' balanceada
    assert match_parens(['())', '(']) == 'Yes'


def test_r1_ordem_s1_e_a_unica_valida():
    # lst = ['(', ')'] -> S1 = '()' balanceada ; S2 = ')(' inválida
    assert match_parens(['(', ')']) == 'Yes'


def test_r1_ambas_ordens_validas():
    # '()' + '()' e '()' + '()' são iguais; ambos caminhos balanceados
    assert match_parens(['()', '()']) == 'Yes'


# ---------------------------------------------------------------------------
# R1 — Valores-limite: strings vazias (laço não executa, val == 0)
# ---------------------------------------------------------------------------

def test_r1_ambas_strings_vazias_retorna_yes():
    # S1 = '' e S2 = '' -> check('') retorna True
    assert match_parens(['', '']) == 'Yes'


def test_r1_uma_string_vazia_outra_balanceada():
    assert match_parens(['', '()']) == 'Yes'


def test_r1_uma_string_vazia_outra_desbalanceada():
    assert match_parens(['', '(']) == 'No'
    assert match_parens(['', ')']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Valores-limite do comparador val < 0 (val == 0 vs val == -1)
# ---------------------------------------------------------------------------

def test_r1_limite_val_zero_nao_dispara_retorno_false():
    # '()' : val vai 1 -> 0 ; não é < 0
    assert match_parens(['()', '']) == 'Yes'


def test_r1_limite_val_menos_um_dispara_retorno_false():
    # ')' : val vai 0 -> -1 ; dispara val < 0
    assert match_parens([')', '']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Valores-limite do comparador val == 0 ao final (val == 1 vs val == 0)
# ---------------------------------------------------------------------------

def test_r1_limite_val_um_ao_final_retorna_false():
    assert match_parens(['(', '']) == 'No'


def test_r1_limite_val_zero_ao_final_retorna_true():
    assert match_parens(['(', ')']) == 'Yes'


# ---------------------------------------------------------------------------
# R1 — Caminho do else: qualquer caractere que não seja '(' decrementa
# ---------------------------------------------------------------------------



def test_r1_multiplas_aberturas_e_fechamentos_balanceados():
    # '(()' + ')' = '(())' balanceada
    assert match_parens(['(()', ')']) == 'Yes'


# ---------------------------------------------------------------------------
# R1 — Operador 'or' em 'Yes' if check(S1) or check(S2) else 'No'
# ---------------------------------------------------------------------------

def test_r1_or_s1_true_s2_false_retorna_yes():
    # S1 = '()' + ')(' = '())(' ; use lst tal que S1 balanceada e S2 não
    # lst = ['()', ')('] -> S1 = '())(' ... ajustado:
    # lst = ['(', ')'] -> S1 = '()' True ; S2 = ')(' False
    assert match_parens(['(', ')']) == 'Yes'


def test_r1_or_s1_false_s2_true_retorna_yes():
    # lst = [')', '('] -> S1 = ')(' False ; S2 = '()' True
    assert match_parens([')', '(']) == 'Yes'


def test_r1_or_ambos_false_retorna_no():
    assert match_parens([')', ')']) == 'No'


def test_r1_or_ambos_true_retorna_yes():
    assert match_parens(['()', '()']) == 'Yes'


# ---------------------------------------------------------------------------
# R1 — Entradas com caracteres fora do domínio ('(' ou ')')
# Comportamento atual: qualquer caractere != '(' é tratado como ')'
# ---------------------------------------------------------------------------

def test_r1_caractere_invalido_tratado_como_fechamento():
    # 'a' é tratado como ')' pelo else
    assert match_parens(['a', '']) == 'No'


def test_r1_espaco_tratado_como_fechamento():
    assert match_parens([' ', '']) == 'No'


def test_r1_caractere_invalido_com_abertura_balanceia():
    # '(' + 'a' -> '(a' : val 1 -> 0 ; balanceada pelo comportamento atual
    assert match_parens(['(', 'a']) == 'Yes'


# ---------------------------------------------------------------------------
# R1 — Strings longas e profundidade de aninhamento
# ---------------------------------------------------------------------------

def test_r1_aninhamento_profundo_balanceado():
    assert match_parens(['(((', ')))']) == 'Yes'


def test_r1_aninhamento_profundo_desbalanceado():
    assert match_parens(['((((', ')))']) == 'No'


def test_r1_string_longa_balanceada():
    assert match_parens(['()' * 100, '']) == 'Yes'


def test_r1_string_longa_desbalanceada():
    assert match_parens(['()' * 100 + '(', '']) == 'No'
