import pytest
from alvo import parse_nested_parens


# ---------------------------------------------------------------------------
# R1 - Exemplo da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring():
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


# ---------------------------------------------------------------------------
# R1 - Caminho: split(' ') + filtro `if x` (grupos vazios são descartados)
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_lista_vazia():
    assert parse_nested_parens('') == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert parse_nested_parens('   ') == []


def test_r1_espacos_multiplos_entre_grupos_sao_ignorados():
    assert parse_nested_parens('(())    ()') == [2, 1]


def test_r1_espaco_no_inicio_e_fim_ignorado():
    assert parse_nested_parens('  (()) () ') == [2, 1]


def test_r1_grupo_unico():
    assert parse_nested_parens('(()())') == [2]


def test_r1_grupos_separados_por_um_espaco_unico():
    assert parse_nested_parens('() ()') == [1, 1]


# ---------------------------------------------------------------------------
# R1 - Caminho: `if c == '('` (ramo verdadeiro) e `else` (ramo falso)
# ---------------------------------------------------------------------------

def test_r1_um_unico_parentese_de_abertura_retorna_profundidade_1():
    # Sem fechamento: a profundidade máxima é atingida na abertura
    assert parse_nested_parens('(') == [1]


def test_r1_um_unico_parentese_de_fechamento_retorna_0():
    # Ramo else sem ramo if prévio: depth vai a -1, max_depth permanece 0
    assert parse_nested_parens(')') == [0]


def test_r1_caracteres_que_nao_sao_parenteses_tratados_como_fechamento():
    # Qualquer caractere diferente de '(' cai no else e decrementa a profundidade
    assert parse_nested_parens('a') == [0]


def test_r1_caractere_nao_parentese_dentro_de_grupo_decrementa_profundidade():
    # '(' -> depth 1, max 1; 'x' -> depth 0; '(' -> depth 1; max continua 1
    assert parse_nested_parens('(x(') == [1]


def test_r1_grupo_com_ordem_invertida_fechamento_antes_de_abertura():
    # ')(' : depth -1 e depois 0; max_depth permanece 0
    assert parse_nested_parens(')(') == [0]


def test_r1_grupo_com_fechamento_excedente_nao_muda_maximo():
    # '())' : depth 1, 0, -1 -> max 1
    assert parse_nested_parens('())') == [1]


# ---------------------------------------------------------------------------
# R1 - Caminho: `max_depth = max(depth, max_depth)` (atualização do máximo)
# ---------------------------------------------------------------------------

def test_r1_profundidade_cresce_monotonicamente():
    assert parse_nested_parens('((((' ) == [4]


def test_r1_profundidade_sobe_e_desce_mantem_maximo_do_pico():
    # sobe a 3, desce a 1, sobe a 2 -> maximo 3
    assert parse_nested_parens('((())(' ) == [3]


def test_r1_maximo_nao_diminui_quando_profundidade_cai():
    assert parse_nested_parens('(((()))') == [4]


def test_r1_pico_no_fim_do_grupo():
    assert parse_nested_parens('()((()))') == [3]


def test_r1_pico_no_inicio_do_grupo():
    assert parse_nested_parens('((()))()') == [3]


def test_r1_profundidade_igual_ao_maximo_nao_altera_resultado():
    # '(()())' atinge 2 duas vezes; máximo permanece 2
    assert parse_nested_parens('(()())') == [2]


# ---------------------------------------------------------------------------
# R1 - Valores-limite de profundidade
# ---------------------------------------------------------------------------

def test_r1_profundidade_zero_grupo_sem_parenteses_de_abertura():
    assert parse_nested_parens('))') == [0]


def test_r1_profundidade_um_par_simples():
    assert parse_nested_parens('()') == [1]


def test_r1_profundidade_dois_pares_sequenciais_mesmo_nivel():
    assert parse_nested_parens('()()') == [1]


def test_r1_profundidade_dois_niveis():
    assert parse_nested_parens('(())') == [2]


def test_r1_profundidade_tres_niveis():
    assert parse_nested_parens('((()))') == [3]


def test_r1_profundidade_grande_dez_niveis():
    s = '(' * 10 + ')' * 10
    assert parse_nested_parens(s) == [10]


def test_r1_profundidade_grande_grupo_multiplos():
    s = '(' * 20 + ')' * 20
    assert parse_nested_parens(s) == [20]


# ---------------------------------------------------------------------------
# R1 - Laço for: entrada multi-grupo com ordem preservada
# ---------------------------------------------------------------------------

def test_r1_resultado_preserva_ordem_dos_grupos():
    assert parse_nested_parens('((())) () (())') == [3, 1, 2]


def test_r1_retorno_e_lista_de_inteiros():
    resultado = parse_nested_parens('(()) ()')
    assert isinstance(resultado, list)
    assert all(isinstance(x, int) for x in resultado)


def test_r1_quantidade_de_elementos_igual_ao_numero_de_grupos_nao_vazios():
    assert len(parse_nested_parens('() () () ()')) == 4


def test_r1_grupos_com_profundidades_variadas_em_sequencia():
    assert parse_nested_parens('() (()) ((())) (((())))') == [1, 2, 3, 4]


# ---------------------------------------------------------------------------
# R1 - Entradas com caracteres de espaço que não são ' ' (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_tabulacao_nao_e_separador_e_faz_parte_do_grupo():
    # split(' ') não separa por \t; o caractere cai no else e decrementa depth
    assert parse_nested_parens('(()\t)') == [2]


def test_r1_quebra_de_linha_nao_e_separador():
    assert parse_nested_parens('(()\n())') == [2]


def test_r1_string_com_apenas_tabulacao_retorna_um_grupo_profundidade_0():
    # '\t' não é vazio após split(' '), então forma um grupo com profundidade 0
    assert parse_nested_parens('\t') == [0]
