import pytest
from alvo import parse_nested_parens


# ---------------------------------------------------------------------------
# R1 — Profundidade máxima de aninhamento por grupo separado por espaços
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo literal da docstring: resultado [2, 3, 1, 3]
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


def test_r1_exemplo_docstring_max_dois_niveis():
    # (()()) tem no máximo dois níveis de aninhamento
    assert parse_nested_parens('(()())') == [2]


def test_r1_exemplo_docstring_tres_niveis():
    # ((())) tem três níveis de aninhamento
    assert parse_nested_parens('((()))') == [3]


# ---------------------------------------------------------------------------
# R1 — Caminho do `if c == '('` (incremento de profundidade e atualização do máximo)
# ---------------------------------------------------------------------------

def test_r1_abre_parenteses_unico_incrementa_profundidade():
    assert parse_nested_parens('(') == [1]


def test_r1_abre_parenteses_sequencial_atinge_maximo():
    assert parse_nested_parens('((((') == [4]


def test_r1_max_depth_nao_diminui_ao_fechar():
    # Após atingir profundidade 3 e fechar tudo, o máximo permanece 3
    assert parse_nested_parens('((()))') == [3]


def test_r1_max_depth_atualizado_apenas_quando_profundidade_sobe():
    # Sobe até 2, desce, sobe até 1: máximo deve ser 2
    assert parse_nested_parens('(()())') == [2]


# ---------------------------------------------------------------------------
# R1 — Caminho do `else` (decremento de profundidade para ')')
# ---------------------------------------------------------------------------

def test_r1_fecha_parenteses_unico_sem_abertura_retorna_zero_profundidade_max():
    # Apenas ')' : depth vai para -1, max_depth permanece 0
    assert parse_nested_parens(')') == [0]


def test_r1_fechamentos_excedentes_nao_alteram_maximo():
    # Profundidade negativa após fechamentos excedentes; máximo ainda é 1
    assert parse_nested_parens('()))') == [1]


def test_r1_profundidade_negativa_seguida_de_abertura():
    # ')(' : depth -1 -> 0; max_depth permanece 0 (0 não supera 0)
    assert parse_nested_parens(')(') == [0]


def test_r1_profundidade_negativa_depois_abre_dois():
    # '))((' : depth -1, -2, -1, 0 ; max_depth permanece 0
    assert parse_nested_parens('))((') == [0]


# ---------------------------------------------------------------------------
# R1 — Laço `for c in s` e `max` (casos de limite de profundidade)
# ---------------------------------------------------------------------------

def test_r1_grupo_vazio_nao_gera_resultado():
    # 'x if x' filtra strings vazias via `if x`
    assert parse_nested_parens('') == []


def test_r1_somente_espacos_nao_gera_resultado():
    # split(' ') gera strings vazias, todas filtradas
    assert parse_nested_parens('   ') == []


def test_r1_espacos_multiplos_entre_grupos_sao_ignorados():
    assert parse_nested_parens('(())    ()') == [2, 1]


def test_r1_espacos_no_inicio_e_no_fim_sao_ignorados():
    assert parse_nested_parens('  (()) ()  ') == [2, 1]


def test_r1_grupo_sem_parenteses_retorna_zero():
    # Caractere que não é '(' cai no else e decrementa; máximo 0
    assert parse_nested_parens('abc') == [0]


def test_r1_caractere_nao_parentese_decrementa_profundidade():
    # 'a' decrementa para -1; '(' sobe para 0; max permanece 0
    assert parse_nested_parens('a(') == [0]


def test_r1_caractere_nao_parentese_entre_aberturas_altera_profundidade():
    # '(' -> 1 (max 1), 'x' -> 0, '(' -> 1, '(' -> 2 (max 2)
    assert parse_nested_parens('(x((') == [2]


# ---------------------------------------------------------------------------
# R1 — Ordem e quantidade de grupos no resultado
# ---------------------------------------------------------------------------

def test_r1_preserva_ordem_dos_grupos():
    assert parse_nested_parens('((())) () (()())') == [3, 1, 2]


def test_r1_um_unico_grupo_retorna_lista_com_um_elemento():
    assert parse_nested_parens('(()())') == [2]


def test_r1_muitos_grupos_mesmo_nivel():
    assert parse_nested_parens('() () () ()') == [1, 1, 1, 1]


def test_r1_grupo_profundo_no_meio():
    assert parse_nested_parens('() (((((()))))) ()') == [1, 6, 1]


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / atípicas tratadas pelo código atual
# ---------------------------------------------------------------------------

def test_r1_tipo_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        parse_nested_parens(None)


def test_r1_tipo_int_levanta_attribute_error():
    with pytest.raises(AttributeError):
        parse_nested_parens(123)


def test_r1_tipo_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        parse_nested_parens(['(()'])


def test_r1_quebra_de_linha_nao_e_separador():
    # Só ' ' (espaço) é separador; '\n' faz parte do grupo e cai no else
    assert parse_nested_parens('(()\n())') == [2]




