import pytest
from alvo import parse_nested_parens


# ---------------------------------------------------------------------------
# R1 — Profundidade máxima de aninhamento por grupo separado por espaços
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo literal da docstring: [2, 3, 1, 3]
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


def test_r1_grupo_unico_dois_niveis():
    assert parse_nested_parens('(()())') == [2]


def test_r1_grupo_unico_tres_niveis():
    assert parse_nested_parens('((()))') == [3]


def test_r1_grupo_par_simples():
    assert parse_nested_parens('()') == [1]


def test_r1_varios_grupos_mesma_profundidade():
    assert parse_nested_parens('() () ()') == [1, 1, 1]


def test_r1_ordem_dos_resultados_preservada():
    assert parse_nested_parens('((())) () (()())') == [3, 1, 2]


# ---------------------------------------------------------------------------
# R1 — Caminho do laço: contagem de profundidade (if '(' / else)
# ---------------------------------------------------------------------------

def test_r1_profundidade_sobe_e_desce_sem_pico_maior():
    # Sobe para 2, desce, sobe para 1: máximo é 2
    assert parse_nested_parens('(())()') == [2]


def test_r1_pico_no_meio_do_grupo():
    # Pico de 3 no meio, depois descida e pico menor
    assert parse_nested_parens('(()((())))') == [4]


def test_r1_profundidade_cresce_linearmente():
    assert parse_nested_parens('(((((((((())))))))))') == [10]


def test_r1_max_depth_atualizado_apenas_em_abertura():
    # Fechamentos não podem atualizar o máximo; primeiro grupo termina
    # em profundidade 0 e o máximo permanece 1.
    assert parse_nested_parens('()()()()') == [1]


# ---------------------------------------------------------------------------
# R1 — Valores-limite: string vazia, grupo vazio, separadores
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_lista_vazia():
    assert parse_nested_parens('') == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    # split(' ') gera strings vazias, filtradas por "if x"
    assert parse_nested_parens('   ') == []


def test_r1_espacos_extras_entre_grupos_ignorados():
    assert parse_nested_parens('(()())    ((()))') == [2, 3]


def test_r1_espaco_no_inicio_e_no_fim_ignorado():
    assert parse_nested_parens('  (()) ()  ') == [2, 1]


def test_r1_um_unico_espaco_entre_grupos():
    assert parse_nested_parens('() ()') == [1, 1]


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / fora da especificação (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_fechamento_sem_abertura_gera_profundidade_zero_negativa_nao_afeta_maximo():
    # depth fica negativo, max_depth nunca passa de 0
    assert parse_nested_parens(')') == [0]


def test_r1_fechamento_antes_de_abertura_nao_altera_resultado_posterior():
    # ')(' : depth -1 -> 0, max = 1
    assert parse_nested_parens(')(') == [1]


def test_r1_grupo_sem_fechamento_conta_abertura():
    assert parse_nested_parens('(((') == [3]


def test_r1_caracteres_nao_parenteses_sao_tratados_como_fechamento():
    # Qualquer caractere que não seja '(' decrementa a profundidade
    assert parse_nested_parens('a(b)c') == [1]


def test_r1_caractere_nao_parentese_decrementa_profundidade():
    # 'x' decrementa: '((x(' -> +1,+1,-1,+1 => max 2
    assert parse_nested_parens('((x(') == [2]


def test_r1_tabulacao_nao_separa_grupos():
    # Apenas ' ' é separador; tab permanece dentro do grupo e é tratado
    # como não-'(' (decrementa). '(\t(' -> +1, -1, +1 => max 1
    assert parse_nested_parens('(\t(') == [1]


def test_r1_quebra_de_linha_nao_separa_grupos():
    # '\n' não é separador; cai no ramo else
    assert parse_nested_parens('(()\n())') == [2]
