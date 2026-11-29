import pytest
from alvo import parse_nested_parens


# R1 — Para cada grupo de parênteses separado por espaços, retornar a profundidade
# máxima de aninhamento. Exemplo da docstring:
# '(()()) ((())) () ((())()())' -> [2, 3, 1, 3]


def test_r1_exemplo_da_docstring():
    # R1: caso exemplo oficial da especificação
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


def test_r1_exemplo_dois_niveis():
    # R1: (()()) tem no máximo dois níveis de aninhamento
    assert parse_nested_parens('(()())') == [2]


def test_r1_exemplo_tres_niveis():
    # R1: ((())) tem três níveis de aninhamento
    assert parse_nested_parens('((()))') == [3]


def test_r1_um_nivel_simples():
    # R1: parênteses sem aninhamento têm profundidade 1
    assert parse_nested_parens('()') == [1]


def test_r1_grupos_sem_aninhamento_separados():
    # R1: cada grupo é avaliado independentemente
    assert parse_nested_parens('() () ()') == [1, 1, 1]


def test_r1_grupo_unico_profundo():
    # R1: profundidade máxima de um grupo com vários níveis
    assert parse_nested_parens('(((((())))))') == [6]


def test_r1_profundidades_variadas_na_mesma_string():
    # R1: cada grupo gera seu próprio valor, na ordem de entrada
    assert parse_nested_parens('((())) () (()())') == [3, 1, 2]


def test_r1_profundidade_depende_do_maximo_nao_da_media():
    # R1: deve ser o nível máximo, não a quantidade de pares
    assert parse_nested_parens('()()()()(())') == [2]


def test_r1_string_vazia_retorna_lista_vazia():
    # R1 (fronteira): sem grupos, não há profundidades a retornar
    assert parse_nested_parens('') == []


def test_r1_espacos_extras_nao_geram_grupos_adicionais():
    # R1 (fronteira): grupos são separados por espaços; espaços extras não criam grupos
    assert parse_nested_parens('  (()())   ((()))  ') == [2, 3]
