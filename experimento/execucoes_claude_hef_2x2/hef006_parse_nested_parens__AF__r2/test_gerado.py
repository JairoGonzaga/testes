import pytest

from alvo import parse_nested_parens


# R1 — Para cada grupo (separado por espaços), retornar a profundidade máxima
# de aninhamento de parênteses.


def test_r1_exemplo_da_docstring():
    # Exemplo literal da especificação
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


def test_r1_um_unico_grupo_dois_niveis():
    # (()()) tem no máximo dois níveis de aninhamento
    assert parse_nested_parens('(()())') == [2]


def test_r1_um_unico_grupo_tres_niveis():
    # ((())) tem três níveis de aninhamento
    assert parse_nested_parens('((()))') == [3]


def test_r1_par_simples_um_nivel():
    # () tem um nível de aninhamento
    assert parse_nested_parens('()') == [1]


def test_r1_grupos_sem_aninhamento_retornam_um():
    assert parse_nested_parens('() () ()') == [1, 1, 1]


def test_r1_grupos_com_profundidades_variadas():
    assert parse_nested_parens('(((((()))))) () (())') == [6, 1, 2]


def test_r1_profundidade_deve_ser_o_maximo_e_nao_a_soma():
    # Pares sequenciais dentro de um grupo não somam níveis
    assert parse_nested_parens('(()()()())') == [2]


def test_r1_ordem_dos_resultados_acompanha_ordem_dos_grupos():
    assert parse_nested_parens('((())) ()') == [3, 1]
    assert parse_nested_parens('() ((()))') == [1, 3]


def test_r1_grupo_com_profundidade_crescente_e_decrescente():
    # Aninhamento até 4 níveis e depois fechamento
    assert parse_nested_parens('(((())))') == [4]
    assert parse_nested_parens('(()(()))') == [3]


def test_r1_espacos_multiplos_entre_grupos():
    # Grupos são separados por espaços; espaços extras não criam grupos
    # adicionais. Verifica-se apenas a sequência de resultados válidos.
    assert parse_nested_parens('(()())  ((()))') == [2, 3]
