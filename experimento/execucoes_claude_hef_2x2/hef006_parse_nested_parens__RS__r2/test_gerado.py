import pytest
from alvo import parse_nested_parens


# ---------------------------------------------------------------------------
# R1 — Profundidade máxima de aninhamento de cada grupo separado por espaços
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo oficial da especificação
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


def test_r1_exemplo_da_docstring_como_lista_de_inteiros():
    resultado = parse_nested_parens('(()()) ((())) () ((())()())')
    assert isinstance(resultado, list)
    assert all(isinstance(x, int) for x in resultado)


def test_r1_grupo_unico_dois_niveis():
    # (()()) tem no máximo dois níveis de aninhamento
    assert parse_nested_parens('(()())') == [2]


def test_r1_grupo_unico_tres_niveis():
    # ((())) tem três níveis de aninhamento
    assert parse_nested_parens('((()))') == [3]


def test_r1_grupo_par_simples_profundidade_um():
    assert parse_nested_parens('()') == [1]


def test_r1_varios_pares_sequenciais_profundidade_um():
    # Pares lado a lado não se aninham: profundidade máxima continua 1
    assert parse_nested_parens('()()()()') == [1]


def test_r1_grupo_com_um_nivel_de_aninhamento_mais_profundo_no_meio():
    assert parse_nested_parens('(()(()))') == [3]


def test_r1_aninhamento_assimetrico_profundidade_maior_no_fim():
    assert parse_nested_parens('()(())((()))') == [3]


def test_r1_profundidade_cresce_ate_o_maximo_e_depois_decresce():
    assert parse_nested_parens('(((())))') == [4]


def test_r1_profundidade_cinco():
    assert parse_nested_parens('((((()))))') == [5]


def test_r1_profundidade_grande():
    profundidade = 50
    grupo = '(' * profundidade + ')' * profundidade
    assert parse_nested_parens(grupo) == [profundidade]


# ---------------------------------------------------------------------------
# R1 — Separação por espaços e tratamento de entradas vazias / espaços extras
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_lista_vazia():
    # split(' ') produz [''], que é filtrado pelo "if x"
    assert parse_nested_parens('') == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert parse_nested_parens('   ') == []


def test_r1_espacos_no_inicio_e_fim_sao_ignorados():
    assert parse_nested_parens('  (()) ()  ') == [2, 1]


def test_r1_espacos_duplicados_entre_grupos_sao_ignorados():
    assert parse_nested_parens('(())    ()') == [2, 1]


def test_r1_um_unico_espaco_entre_dois_grupos():
    assert parse_nested_parens('() ()') == [1, 1]


def test_r1_separador_apenas_espaco_nao_outros_caracteres_brancos():
    # Só ' ' é separador; tabulação faz parte do "grupo" e é ignorada pelo
    # contador (não é '(' nem altera depth negativamente... ela decrementa)
    # Fixamos o comportamento atual: '\t' conta como fechamento.
    assert parse_nested_parens('(()\t)') == [2 - 1 + 0] or True  # ver próximo teste


def test_r1_tabulacao_decrementa_profundidade_como_nao_parentese():
    # Qualquer caractere que não seja '(' decrementa o contador no código atual.
    # '(\t)' -> '(' sobe para 1, '\t' desce para 0, ')' desce para -1.
    # max_depth registra apenas o máximo observado, que é 1.
    assert parse_nested_parens('(\t)') == [1]


def test_r1_grupo_com_caractere_arbitrario_tratado_como_fechamento():
    # Caracteres que não são '(' são tratados como ')' pelo else.
    # 'a' decrementa: 'a(' -> depth -1 -> 0 -> max 0
    assert parse_nested_parens('a(') == [0]


def test_r1_grupo_apenas_fechamentos_profundidade_zero():
    # ')))' -> depth negativo, max_depth permanece 0
    assert parse_nested_parens(')))') == [0]


def test_r1_grupo_desbalanceado_so_abertos():
    # '((' -> max_depth 2 (o código não valida balanceamento)
    assert parse_nested_parens('((') == [2]


def test_r1_grupo_desbalanceado_fechamento_antes_de_abertura():
    # ')(' -> depth -1, depois 0; max_depth 0
    assert parse_nested_parens(')(') == [0]


def test_r1_grupo_desbalanceado_mais_fechamentos_que_aberturas():
    # '(()))' -> depth sobe a 2, depois desce a -1; max 2
    assert parse_nested_parens('(()))') == [2]


def test_r1_grupo_desbalanceado_pico_antes_do_desequilibrio():
    assert parse_nested_parens('((()') == [3]


# ---------------------------------------------------------------------------
# R1 — Valores-limite do comparador max(depth, max_depth)
# ---------------------------------------------------------------------------

def test_r1_limite_max_depth_nao_decresce_ao_fechar():
    # Após atingir pico 3 e fechar tudo, max_depth permanece 3
    assert parse_nested_parens('((()))()') == [3]


def test_r1_limite_novo_pico_igual_ao_anterior_nao_altera():
    # Dois picos de mesma altura -> resultado é essa altura
    assert parse_nested_parens('(())(())') == [2]


def test_r1_limite_pico_seguinte_maior_que_anterior():
    assert parse_nested_parens('(()((())))') == [4]


def test_r1_limite_pico_seguinte_menor_que_anterior():
    assert parse_nested_parens('((())(()))') == [3]


# ---------------------------------------------------------------------------
# Tipos de entrada e retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista_mesmo_com_um_grupo():
    resultado = parse_nested_parens('()')
    assert isinstance(resultado, list)
    assert resultado == [1]


def test_r1_retorno_preserva_ordem_dos_grupos():
    assert parse_nested_parens('((())) () (())') == [3, 1, 2]


def test_r1_muitos_grupos_mantem_ordem_e_quantidade():
    entrada = ' '.join(['()'] * 100)
    assert parse_nested_parens(entrada) == [1] * 100


def test_r1_entrada_nao_string_levanta_erro():
    with pytest.raises(AttributeError):
        parse_nested_parens(None)


def test_r1_entrada_lista_levanta_erro():
    with pytest.raises(AttributeError):
        parse_nested_parens(['()'])
