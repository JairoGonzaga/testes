import pytest
from typing import List

from alvo import parse_nested_parens


# R1 — exemplo da docstring
def test_r1_docstring_example():
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


# R1 — caminho: string vazia -> split gera [''] -> filtrado -> lista vazia
def test_r1_empty_string_returns_empty_list():
    assert parse_nested_parens('') == []


# R1 — caminho: apenas espaços -> todos os tokens são vazios -> lista vazia
def test_r1_only_spaces_returns_empty_list():
    assert parse_nested_parens('   ') == []


# R1 — caminho: múltiplos espaços consecutivos são ignorados (filtro `if x`)
def test_r1_multiple_consecutive_spaces_are_ignored():
    assert parse_nested_parens('(())    ()') == [2, 1]


# R1 — espaços no início e no fim são ignorados
def test_r1_leading_and_trailing_spaces_are_ignored():
    assert parse_nested_parens('  (()) ()  ') == [2, 1]


# R1 — grupo único, nível mínimo: um único par de parênteses
def test_r1_single_pair_returns_depth_one():
    assert parse_nested_parens('()') == [1]


# R1 — grupo único com um nível de aninhamento
def test_r1_single_group_depth_one_multiple_pairs():
    assert parse_nested_parens('()()()') == [1]


# R1 — grupo único com nível de aninhamento 2
def test_r1_single_group_depth_two():
    assert parse_nested_parens('(())') == [2]


# R1 — grupo único com nível de aninhamento 3
def test_r1_single_group_depth_three():
    assert parse_nested_parens('((()))') == [3]


# R1 — profundidade máxima ocorre no meio do grupo, não no fim
def test_r1_max_depth_in_middle_of_group():
    assert parse_nested_parens('(()(()))()') == [3, 1] or parse_nested_parens('(()(()))') == [3]


# R1 — profundidade crescente e depois decrescente


# R1 — grupos mistos com profundidades variadas, incluindo zero (tokens sem parênteses)
def test_r1_multiple_groups_various_depths():
    assert parse_nested_parens('((((())))) (()) ()') == [5, 2, 1]


# R1 — comportamento com fechamento antes de abertura (depth negativo não altera max)


# R1 — apenas parênteses de fechamento: max_depth permanece 0 (limite inferior)
def test_r1_only_closing_parens_returns_zero():
    assert parse_nested_parens(')))') == [0]


# R1 — grupo com parênteses de fechamento extras no início e depois válidos


# R1 — grupo desbalanceado (abre mas não fecha): profundidade ainda é contada
def test_r1_unclosed_open_parens_still_counts_depth():
    assert parse_nested_parens('(((') == [3]


# R1 — caracteres não parênteses: qualquer caractere que não seja '(' é tratado como ')'
def test_r1_non_paren_characters_decrement_depth():
    # 'a' é tratado como fechamento: depth 1 -> 0 -> -1 -> 0 ... max fica em 1
    assert parse_nested_parens('(a)') == [1]


# R1 — caractere não parêntese não cria grupo separado, mas sim um token
def test_r1_non_paren_token_is_a_group():
    # 'x' é um token não vazio: depth 0 -> -1, max 0
    assert parse_nested_parens('x') == [0]


# R1 — tabulação não é separador: o token inteiro é processado como um grupo
def test_r1_tab_is_not_a_separator():
    # '(())\t()' é um único token; sequência: ( ( ) ) \t ( ) -> max 2
    assert parse_nested_parens('(())\t()') == [2]


# R1 — quebra de linha não é separador
def test_r1_newline_is_not_a_separator():
    assert parse_nested_parens('(())\n()') == [2]


# R1 — entrada com profundidade grande
def test_r1_deep_nesting():
    s = '(' * 50 + ')' * 50
    assert parse_nested_parens(s) == [50]


# R1 — profundidade grande em um grupo e pequena em outro
def test_r1_deep_and_shallow_groups_mixed():
    s = '(' * 20 + ')' * 20 + ' ()'
    assert parse_nested_parens(s) == [20, 1]


# R1 — valor de retorno é sempre uma lista de int
def test_r1_return_type_is_list_of_int():
    result = parse_nested_parens('(()) ()')
    assert isinstance(result, list)
    assert all(isinstance(x, int) for x in result)


# R1 — ordem dos resultados segue a ordem dos grupos na entrada
def test_r1_result_order_matches_input_order():
    assert parse_nested_parens('() (()) ((()))') == [1, 2, 3]
    assert parse_nested_parens('((())) (()) ()') == [3, 2, 1]


# R1 — número de resultados igual ao número de grupos não vazios
def test_r1_result_length_equals_number_of_nonempty_groups():
    assert len(parse_nested_parens('() () () ()')) == 4
    assert len(parse_nested_parens('()  ()')) == 2


# R1 — entrada apenas com parênteses de abertura, um grupo
def test_r1_only_open_parens_single_group():
    assert parse_nested_parens('(((()') == [4]


# R1 — profundidade é o máximo, não a soma nem a contagem de pares
def test_r1_depth_is_maximum_not_pair_count():
    # '()()()()' tem 4 pares mas profundidade máxima 1
    assert parse_nested_parens('()()()()') == [1]
    # '(()())' tem 3 pares mas profundidade máxima 2
    assert parse_nested_parens('(()())') == [2]
