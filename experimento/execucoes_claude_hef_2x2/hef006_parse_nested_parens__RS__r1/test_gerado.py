import pytest
from alvo import parse_nested_parens


# ---------------------------------------------------------------------------
# R1 - Profundidade máxima de aninhamento por grupo, grupos separados por espaço
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo literal da especificação
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


def test_r1_exemplo_docstring_profundidades_explicitas():
    # (()()) -> 2, ((())) -> 3, () -> 1, ((())()()) -> 3
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


def test_r1_um_unico_grupo_dois_niveis():
    assert parse_nested_parens('(()())') == [2]


def test_r1_um_unico_grupo_tres_niveis():
    assert parse_nested_parens('((()))') == [3]


def test_r1_grupo_simples_um_nivel():
    assert parse_nested_parens('()') == [1]


def test_r1_varios_grupos_mesma_profundidade():
    assert parse_nested_parens('() () ()') == [1, 1, 1]


def test_r1_ordem_dos_resultados_preservada():
    assert parse_nested_parens('((())) () (()())') == [3, 1, 2]


def test_r1_ordem_inversa_preservada():
    assert parse_nested_parens('(()()) () ((()))') == [2, 1, 3]


# ---------------------------------------------------------------------------
# R1 - Caminho do laço: incremento (c == '(') e decremento (else)
# ---------------------------------------------------------------------------

def test_r1_incremento_ao_abrir_parentese_profundidade_um():
    # Garante que '(' incrementa depth e atualiza max_depth
    assert parse_nested_parens('(') == [1]


def test_r1_decremento_ao_fechar_parentese_apos_pico():
    # Pico em 2, depois fecha: max deve permanecer 2
    assert parse_nested_parens('(())') == [2]


def test_r1_max_depth_nao_diminui_apos_fechamento():
    # Pico em 1 seguido de abertura e fechamento sem superar o pico
    assert parse_nested_parens('()()') == [1]


def test_r1_max_depth_atualizado_somente_quando_depth_supera():
    # Sobe até 3, desce a 1, sobe a 2: max continua 3
    assert parse_nested_parens('((()) ())'.replace(' ', '')) == [3]


def test_r1_profundidade_cai_para_zero_entre_grupos():
    # Após fechar o grupo, depth volta a zero; grupo seguinte começa do zero
    assert parse_nested_parens('(()) (())') == [2, 2]


def test_r1_profundidade_negativa_intermediaria_nao_afeta_maximo():
    # Caracteres ')' extras fazem depth negativo; max_depth não é reduzido
    assert parse_nested_parens('))((') == [1]


def test_r1_pico_no_meio_do_grupo():
    assert parse_nested_parens('(()(()))') == [3]


# ---------------------------------------------------------------------------
# R1 - Fronteiras de split(' ') e filtro `if x`
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_lista_vazia():
    # split(' ') gera [''], filtrado por `if x`
    assert parse_nested_parens('') == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert parse_nested_parens('   ') == []


def test_r1_espacos_multiplos_entre_grupos_ignorados():
    # Múltiplos espaços geram strings vazias, que são descartadas
    assert parse_nested_parens('(())    ()') == [2, 1]


def test_r1_espaco_inicial_ignorado():
    assert parse_nested_parens(' (())') == [2]


def test_r1_espaco_final_ignorado():
    assert parse_nested_parens('(()) ') == [2]


def test_r1_espacos_inicial_e_final_ignorados():
    assert parse_nested_parens('  ()  ') == [1]


def test_r1_string_sem_espacos_e_um_unico_grupo():
    assert parse_nested_parens('(()())') == [2]


def test_r1_tabulacao_nao_e_separador():
    # Apenas ' ' é separador; '\t' faz parte do grupo e é tratado como caractere não '('
    assert parse_nested_parens('(\t)') == [1]


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / caracteres fora de '(' e ')'
# ---------------------------------------------------------------------------

def test_r1_fechamento_sem_abertura_retorna_zero_profundidade():
    # Qualquer caractere diferente de '(' decrementa depth
    assert parse_nested_parens(')') == [0]


def test_r1_caractere_nao_parentese_decrementa_depth():
    # 'a' é tratado como fechamento
    assert parse_nested_parens('(a)') == [1]


def test_r1_caracteres_alfanumericos_tratados_como_fechamento():
    assert parse_nested_parens('abc') == [0]


def test_r1_grupo_apenas_fechamentos():
    assert parse_nested_parens('))))') == [0]


def test_r1_grupo_desbalanceado_abertura_sem_fechamento():
    assert parse_nested_parens('(((') == [3]


def test_r1_grupo_desbalanceado_mistura():
    # '(()' -> pico 2
    assert parse_nested_parens('(()') == [2]


def test_r1_mistura_validos_e_invalidos_em_grupos_distintos():
    assert parse_nested_parens('(()) )) (') == [2, 0, 1]


def test_r1_caractere_especial_como_separador_nao_divide():
    # Vírgula não é separador: string inteira é um grupo
    assert parse_nested_parens('(),()') == [1]


def test_r1_newline_nao_e_separador():
    assert parse_nested_parens('(())\n()') == [2]


# ---------------------------------------------------------------------------
# R1 - Valores-limite de profundidade
# ---------------------------------------------------------------------------

def test_r1_profundidade_zero_grupo_sem_parenteses_validos():
    assert parse_nested_parens('x') == [0]


def test_r1_profundidade_um_limite_inferior_valido():
    assert parse_nested_parens('()') == [1]


def test_r1_profundidade_dois_limite_entre_um_e_tres():
    assert parse_nested_parens('(())') == [2]


def test_r1_profundidade_grande_aninhamento():
    depth = 50
    grupo = '(' * depth + ')' * depth
    assert parse_nested_parens(grupo) == [depth]


def test_r1_muitos_grupos_com_profundidades_variadas():
    entrada = ' '.join(['(' * i + ')' * i for i in range(1, 6)])
    assert parse_nested_parens(entrada) == [1, 2, 3, 4, 5]


# ---------------------------------------------------------------------------
# R1 - Tipo de retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista():
    assert isinstance(parse_nested_parens('()'), list)


def test_r1_retorno_contem_inteiros():
    resultado = parse_nested_parens('(()) ()')
    assert all(isinstance(x, int) for x in resultado)


def test_r1_retorno_vazio_e_lista_vazia_do_tipo_list():
    resultado = parse_nested_parens('')
    assert isinstance(resultado, list)
    assert resultado == []
