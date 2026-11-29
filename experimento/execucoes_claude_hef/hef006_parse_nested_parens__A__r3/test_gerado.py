import pytest
from alvo import parse_nested_parens


# R1 — Exemplo da docstring: uma lista de profundidades, uma por grupo separado por espaços.
def test_r1_exemplo_da_docstring():
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


# R1 — Exemplos citados explicitamente na docstring.
def test_r1_dois_niveis_em_grupo_com_pares_irmaos():
    # "(()())" tem no máximo dois níveis de aninhamento.
    assert parse_nested_parens('(()())') == [2]


def test_r1_tres_niveis_em_grupo_aninhado_simples():
    # "((()))" tem três níveis de aninhamento.
    assert parse_nested_parens('((()))') == [3]


# R1 — Cada grupo gera exatamente uma profundidade, na mesma ordem em que aparece.
def test_r1_resultado_preserva_ordem_dos_grupos():
    assert parse_nested_parens('((())) (()) ()') == [3, 2, 1]


# R1 — Grupo de um único par de parênteses tem profundidade 1 (fronteira inferior não vazia).
def test_r1_grupo_par_simples_tem_profundidade_um():
    assert parse_nested_parens('()') == [1]


# R1 — Profundidade é o nível máximo, não a soma nem a contagem de pares.
def test_r1_profundidade_maxima_nao_soma_de_pares():
    # "()()()" tem três pares, mas nível máximo de aninhamento 1.
    assert parse_nested_parens('()()()') == [1]


def test_r1_profundidade_maxima_em_grupo_misto():
    # Aninhamento máximo ocorre no trecho mais profundo "(((())))" -> 4.
    assert parse_nested_parens('(()(((()))))') == [4]


# R1 — Múltiplos espaços separadores não são grupos de conteúdo; resultado depende apenas dos grupos.
def test_r1_separadores_espacos_multiplos_nao_geram_grupos_extras():
    assert parse_nested_parens('(()())   ((()))') == [2, 3]


# R1 — Entrada vazia: nenhum grupo, portanto lista vazia (valor-limite).
def test_r1_entrada_vazia_retorna_lista_vazia():
    assert parse_nested_parens('') == []


# R1 — Uma sequência de grupos com profundidades variadas, incluindo o valor máximo do exemplo.
def test_r1_varios_grupos_profundidades_variadas():
    assert parse_nested_parens('() (()) ((())) (((())))') == [1, 2, 3, 4]
