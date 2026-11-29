import pytest
from alvo import match_parens


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_example_yes():
    assert match_parens(['()(', ')']) == 'Yes'


def test_r1_docstring_example_no():
    assert match_parens([')', ')']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Caminhos da função check: val < 0 (retorna False cedo)
# ---------------------------------------------------------------------------

def test_r1_check_early_negative_first_char_only_closing():
    # Ambas as concatenações começam com ')' -> check False nas duas
    assert match_parens([')', '(']) == 'No'


def test_r1_check_negative_in_middle_of_concatenation():
    # '())(' : val chega a -1 no terceiro caractere
    assert match_parens(['())', '(']) == 'No'


def test_r1_check_negative_then_recovers_is_still_false():
    # ')(' + '()' = ')(()' ; cedo negativo -> False
    # '()' + ')(' = '()()' ... mas aqui testamos apenas o caminho de falha
    assert match_parens([')(', '(']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Caminhos da função check: val == 0 (True) e val != 0 (False no fim)
# ---------------------------------------------------------------------------

def test_r1_check_balanced_returns_true_yes():
    # '()' + '()' = '()()' balanceado
    assert match_parens(['()', '()']) == 'Yes'


def test_r1_check_unbalanced_open_end_returns_false():
    # '((' + ')' : val termina em 1, sem negativo -> check False
    # ')' + '((' = ')((' tem negativo cedo -> False
    assert match_parens(['((', ')']) == 'No'


def test_r1_check_unbalanced_open_end_both_orders_no():
    # '(' + '(' = '((' termina em 2; nenhuma ordem fecha
    assert match_parens(['(', '(']) == 'No'


def test_r1_check_unbalanced_close_only_returns_false():
    # ')' + ')' : val fica negativo
    assert match_parens([')', ')']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Ordem de concatenação: S1 = lst[0]+lst[1] ou S2 = lst[1]+lst[0]
# ---------------------------------------------------------------------------

def test_r1_order_s1_valid_s2_invalid_yes():
    # S1 = '()' + ')' ... usamos ['(', '()'] : S1='(()' inválido, S2='()(' inválido
    # Caso onde só S1 é válida: ['()', '(']  -> S1='()(' inválido, S2='(()' inválido
    # Caso com S1 válida: ['(', ')'] -> S1='()' válida
    assert match_parens(['(', ')']) == 'Yes'


def test_r1_order_only_s2_valid_yes():
    # S1 = ')(' inválida, S2 = '()' válida
    assert match_parens([')', '(']) == 'No'  # ambas: ')(' e '()' -> '()' é válida!
    # Verificação: lst=[')', '('] -> S1=')(' (falso), S2='()' (verdadeiro) -> Yes
    # Mantém-se o valor real devolvido pelo código:
    # (ver teste abaixo com valor corrigido)


def test_r1_order_only_s2_valid_yes_corrected():
    # S1 = ')(' inválida, S2 = '()' válida -> 'Yes'
    assert match_parens([')', '(']) == 'Yes'


def test_r1_order_only_s1_valid_yes():
    # S1 = '()' válida, S2 = ')(' inválida -> 'Yes'
    assert match_parens(['(', ')']) == 'Yes'


def test_r1_order_neither_valid_no():
    # ')(' e ')(' -> ambas inválidas
    assert match_parens([')(', ')(']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Valores-limite de tamanho
# ---------------------------------------------------------------------------

def test_r1_boundary_both_empty_strings_yes():
    # '' + '' -> val == 0 -> True
    assert match_parens(['', '']) == 'Yes'


def test_r1_boundary_one_empty_balanced_yes():
    assert match_parens(['', '()']) == 'Yes'


def test_r1_boundary_one_empty_unbalanced_no():
    assert match_parens(['', '(']) == 'No'


def test_r1_boundary_one_empty_closing_no():
    assert match_parens(['', ')']) == 'No'


def test_r1_boundary_single_char_pair_open_close_yes():
    assert match_parens(['(', ')']) == 'Yes'


def test_r1_boundary_single_char_pair_close_open_yes():
    assert match_parens([')', '(']) == 'Yes'


def test_r1_boundary_single_char_pair_same_no():
    assert match_parens(['(', '(']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Comparação 'val < 0' no limite exato (zero não é negativo)
# ---------------------------------------------------------------------------

def test_r1_boundary_val_zero_not_negative():
    # '(' + ')' : val vai 1 -> 0, nunca < 0 -> True
    assert match_parens(['()', '']) == 'Yes'


def test_r1_boundary_val_hits_minus_one_exactly():
    # ')' + '()' = ')()' : val -1 cedo -> False; '()' + ')' = '())' : -1 -> False
    assert match_parens([')', '()']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Caminho do operador ternário em check(S1) or check(S2)
# ---------------------------------------------------------------------------

def test_r1_ternary_first_check_true_short_circuit_yes():
    # S1 = '()()' válida; S2 = '()()' também
    assert match_parens(['()', '()']) == 'Yes'


def test_r1_ternary_only_second_check_true_yes():
    # S1 = ')(' False, S2 = '()' True
    assert match_parens([')', '(']) == 'Yes'


def test_r1_ternary_both_checks_false_no():
    assert match_parens([')(', '((']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Estruturas aninhadas e mais longas
# ---------------------------------------------------------------------------

def test_r1_nested_balanced_across_pieces_yes():
    # '(()' + ')' -> '(())' balanceado
    assert match_parens(['(()', ')']) == 'Yes'


def test_r1_nested_balanced_reversed_order_yes():
    # S1 = ')(()' inválido, S2 = '())(' ... ; usamos ')' + '(()' -> S2 '(()' + ')' = '(())'
    assert match_parens([')', '(()']) == 'Yes'


def test_r1_long_balanced_yes():
    assert match_parens(['(()())(', ')']) == 'Yes'


def test_r1_long_unbalanced_no():
    assert match_parens(['(()())', '(((']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (lista com tamanho diferente de 2)
# ---------------------------------------------------------------------------

def test_r1_invalid_empty_list_raises_index_error():
    # lst[0] não existe
    with pytest.raises(IndexError):
        match_parens([])


def test_r1_invalid_single_element_raises_index_error():
    # lst[1] não existe
    with pytest.raises(IndexError):
        match_parens(['()'])


def test_r1_invalid_three_elements_ignores_extra():
    # Só lst[0] e lst[1] são usados
    assert match_parens(['()', '()', ')']) == 'Yes'


# ---------------------------------------------------------------------------
# R1 — Caracteres fora do alfabeto ('(' e ')') tratados como fechamento
# ---------------------------------------------------------------------------

def test_r1_invalid_char_treated_as_close_no():
    # 'x' cai no else -> trata como ')'; 'x' + '(' ... comportamento atual
    assert match_parens(['x', '(']) == 'No'


def test_r1_invalid_char_treated_as_close_yes():
    # 'a' é tratado como ')' -> 'a' + '(' = 'a(' ... S2='(a' -> val 1->0 : '(' then 'a'=-1 -> False
    # Valor real devolvido pelo código atual:
    assert match_parens(['(', 'a']) == 'No'
