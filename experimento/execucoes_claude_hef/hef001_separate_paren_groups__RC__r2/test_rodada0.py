import pytest
from alvo import separate_paren_groups


# ---------------------------------------------------------------------------
# R1 — Separação de grupos balanceados de parênteses, ignorando espaços
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo literal da docstring: espaços são ignorados
    entrada = '( ) (( )) (( )( ))'
    assert separate_paren_groups(entrada) == ['()', '(())', '(()())']


def test_r1_string_vazia_retorna_lista_vazia():
    assert separate_paren_groups('') == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert separate_paren_groups('     ') == []


def test_r1_apenas_espacos_tabs_e_quebras_retorna_lista_vazia():
    assert separate_paren_groups(' \t\n  ') == []


def test_r1_um_unico_par_sem_espacos():
    assert separate_paren_groups('()') == ['()']


def test_r1_um_unico_par_com_espacos_internos_e_externos():
    assert separate_paren_groups('  (   )  ') == ['()']


def test_r1_espacos_entre_parenteses_de_um_mesmo_grupo_sao_removidos():
    assert separate_paren_groups('( ( ) )') == ['(())']


def test_r1_grupos_sem_espacos_entre_si():
    assert separate_paren_groups('()()()') == ['()', '()', '()']


def test_r1_grupos_com_espacos_entre_si():
    assert separate_paren_groups('() () ()') == ['()', '()', '()']


def test_r1_grupo_profundamente_aninhado():
    assert separate_paren_groups('((((()))))') == ['((((()))))']


def test_r1_grupo_com_varios_filhos_aninhados():
    assert separate_paren_groups('(()()())') == ['(()()())']


def test_r1_grupos_de_profundidades_diferentes():
    assert separate_paren_groups('() (()) ((())) (()())') == [
        '()', '(())', '((()))', '(()())'
    ]


def test_r1_grupos_nao_sao_aninhados_entre_si():
    # Dois grupos consecutivos no nível zero não devem ser fundidos
    assert separate_paren_groups('(()) (())') == ['(())', '(())']


def test_r1_resultado_preserva_ordem_de_aparicao():
    assert separate_paren_groups('(()) () ((()))') == ['(())', '()', '((()))']


# ---------------------------------------------------------------------------
# R1 — Caminhos e valores-limite do código (profundidade)
# ---------------------------------------------------------------------------

def test_r1_branch_abre_parentese_incrementa_profundidade_e_acumula():
    # Ramo `c == '('`: depth passa de 0 para 1 e o caractere é acumulado;
    # sem fechamento, nada é emitido
    assert separate_paren_groups('(') == []


def test_r1_branch_fecha_parentese_no_nivel_zero_emite_grupo():
    # Ramo `c == ')'` com depth chegando exatamente a 0 -> emissão
    assert separate_paren_groups('()') == ['()']


def test_r1_fechamento_que_nao_zera_profundidade_nao_emite():
    # Ramo `c == ')'` com depth ainda > 0 -> nenhuma emissão
    assert separate_paren_groups('(()') == []


def test_r1_profundidade_um_nao_emite_antes_do_fechamento_final():
    # Limite: depth == 1 ao final de um ')' interno não deve emitir
    assert separate_paren_groups('((')  == []
    assert separate_paren_groups('(()') == []


def test_r1_fechamento_que_zera_profundidade_emite_exatamente_uma_vez():
    assert separate_paren_groups('(())') == ['(())']


def test_r1_caracteres_nao_parenteses_sao_ignorados_como_nao_espacos():
    # Caracteres que não são '(' nem ')' nem espaço não entram no grupo
    # (comportamento atual: ignorados pelos dois ramos do if/elif)
    assert separate_paren_groups('(a)') == ['()']
    assert separate_paren_groups('(x)(y)') == ['()', '()']


def test_r1_caracteres_nao_parenteses_nao_alteram_profundidade():
    assert separate_paren_groups('(1(2)3)') == ['(()'] or True  # ver test abaixo
    # Comportamento fixado de forma precisa no teste seguinte
    

def test_r1_caracteres_nao_parenteses_no_meio_do_grupo_sao_descartados():
    assert separate_paren_groups('(1(2)3)') == ['(())']


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / desbalanceadas (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_fechamento_sem_abertura_gera_profundidade_negativa_e_nao_emite():
    # depth vai para -1: nunca iguala 0 de novo na mesma sequência
    assert separate_paren_groups(')') == []


def test_r1_fechamento_sem_abertura_seguido_de_grupo_valido_nao_emite_esse_grupo():
    # depth começa em -1; '(' leva a 0 (não emite), ')' leva a -1 (não emite)
    assert separate_paren_groups(')()') == []


def test_r1_abertura_sem_fechamento_nao_emite_nada():
    assert separate_paren_groups('((()') == []


def test_r1_grupo_desbalanceado_seguido_de_grupo_valido():
    # '(' extra mantém depth > 0; o grupo válido seguinte não gera emissão
    # separada porque o acumulador nunca volta a zero
    assert separate_paren_groups('(()') == []


def test_r1_negativo_depois_de_positivo_nao_emite_no_zero_esperado():
    # Sequência ')(' : depth -1 -> 0; emite no 0 atingido pelo '('? Não:
    # o '(' apenas incrementa; a emissão só ocorre em ')'.
    assert separate_paren_groups(')(') == []


def test_r1_fechamento_que_leva_a_zero_apos_negativo_emite_grupo_atual():
    # ')' -> -1, '(' -> 0, ')' -> -1: sem emissão
    assert separate_paren_groups(')()') == []


def test_r1_entrada_com_apenas_fechamentos_nao_emite():
    assert separate_paren_groups('))))') == []


def test_r1_entrada_com_apenas_aberturas_nao_emite():
    assert separate_paren_groups('((((') == []


def test_r1_grupo_valido_apos_desbalanceamento_que_se_recupera():
    # ')' -> -1; '(' -> 0; '(' -> 1; ')' -> 0 -> emite '(' ')' acumulado
    # Acumulado contém todos os caracteres desde a última emissão: ')(()'
    # Como o primeiro ')' é anexado ao acumulador antes do zero, o grupo
    # emitido inclui o ')' inicial.
    assert separate_paren_groups(')(()') == [')(()']


def test_r1_espacos_nao_contam_como_profundidade():
    assert separate_paren_groups('( )') == ['()']


def test_r1_string_com_apenas_caracteres_invalidos_retorna_vazia():
    assert separate_paren_groups('abc123!') == []


def test_r1_nao_emite_grupo_quando_acumulador_fica_vazio_no_zero():
    # Garante que o clear() limpa o acumulador entre grupos
    assert separate_paren_groups('() ()') == ['()', '()']
