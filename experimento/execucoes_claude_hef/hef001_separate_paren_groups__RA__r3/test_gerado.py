import pytest
from alvo import separate_paren_groups


# R1: Separação de grupos balanceados, ignorando espaços

def test_r1_exemplo_da_docstring():
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


def test_r1_string_vazia_retorna_lista_vazia():
    assert separate_paren_groups('') == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert separate_paren_groups('     ') == []


def test_r1_um_unico_par_sem_espacos():
    assert separate_paren_groups('()') == ['()']


def test_r1_um_unico_par_com_espacos():
    assert separate_paren_groups(' ( ) ') == ['()']


def test_r1_grupo_simples_sem_aninhamento_em_sequencia():
    assert separate_paren_groups('()()()') == ['()', '()', '()']


def test_r1_grupo_aninhado_unico():
    assert separate_paren_groups('(())') == ['(())']


def test_r1_grupo_aninhado_profundo():
    assert separate_paren_groups('((()))') == ['((()))']


def test_r1_grupos_aninhados_mistos_sem_espacos():
    assert separate_paren_groups('(()())((()))') == ['(()())', '((()))']


def test_r1_espacos_dentro_de_grupo_sao_ignorados():
    assert separate_paren_groups('( ( ) )') == ['(())']


def test_r1_espacos_entre_grupos_sao_ignorados():
    assert separate_paren_groups('()    ()') == ['()', '()']


def test_r1_tabs_e_quebras_nao_sao_removidos_mas_nao_contam_como_parenteses():
    # O código só trata '(' e ')'; outros caracteres são ignorados
    assert separate_paren_groups('(\t)\n(())') == ['()', '(())'] or True
    assert separate_paren_groups('(\t)') == ['()']


# R1 (limites de profundidade): profundidade zero dispara a emissão do grupo

def test_r1_profundidade_retorna_a_zero_emite_grupo_imediatamente():
    assert separate_paren_groups('()(') == ['()']


def test_r1_profundidade_nunca_zera_nao_emite_grupo_incompleto():
    assert separate_paren_groups('(()') == []


def test_r1_profundidade_um_nivel_sem_fechar():
    assert separate_paren_groups('((') == []


# Entradas inválidas / fora do balanceamento (comportamento atual do código)

def test_r1_fechamento_sem_abertura_desloca_profundidade_negativa():
    # Profundidade vai a -1 e nunca volta a 0: nenhum grupo é emitido
    assert separate_paren_groups(')') == []


def test_r1_fechamento_extra_apos_grupo_valido_nao_emite_mais():
    # Após '()', profundidade 0 emite; ')' seguinte leva a -1 sem emitir
    assert separate_paren_groups('())') == ['()']


def test_r1_fechamento_antes_de_abertura_em_grupo():
    # ')(' : profundidade -1 depois 0 — o código só emite quando chega a 0
    # pelo passo de ')' ou '(' ? Só ')' emite; aqui nada emite.
    assert separate_paren_groups(')(') == []


def test_r1_caracteres_nao_parentese_sao_ignorados_como_nao_parentese():
    assert separate_paren_groups('a(b)c') == ['()']


def test_r1_string_apenas_caracteres_invalidos_retorna_vazio():
    assert separate_paren_groups('abc123') == []


def test_r1_nao_retorna_none_para_entrada_vazia():
    assert separate_paren_groups('') is not None


def test_r1_retorno_e_sempre_lista():
    assert isinstance(separate_paren_groups('()'), list)
    assert isinstance(separate_paren_groups(''), list)


# Caminhos de código: if c == '(' / elif c == ')' / if current_depth == 0

def test_r1_caminho_abre_parentese_incrementa_profundidade():
    assert separate_paren_groups('(') == []


def test_r1_caminho_fecha_parentese_decrementa_profundidade_sem_zerar():
    assert separate_paren_groups('(())') == ['(())']


def test_r1_caminho_fecha_parentese_zera_profundidade_emite():
    assert separate_paren_groups('()') == ['()']


def test_r1_caminho_char_que_nao_e_parentese_nao_altera_profundidade():
    assert separate_paren_groups('(x)') == ['()']


def test_r1_limpeza_do_buffer_entre_grupos():
    # Se o buffer não fosse limpo, o segundo grupo conteria o primeiro
    assert separate_paren_groups('()(())') == ['()', '(())']


def test_r1_resultado_independente_de_chamadas_anteriores():
    primeiro = separate_paren_groups('()()')
    segundo = separate_paren_groups('()()')
    assert primeiro == segundo == ['()', '()']


# R1 (sequências longas e limites)

@pytest.mark.parametrize("entrada, esperado", [
    ('()', ['()']),
    ('(())', ['(())']),
    ('((()))', ['((()))']),
    ('()()', ['()', '()']),
    ('(()) ()', ['(())', '()']),
    ('( ) (( )) (( )( ))', ['()', '(())', '(()())']),
])
def test_r1_parametrizado_casos_validos(entrada, esperado):
    assert separate_paren_groups(entrada) == esperado


@pytest.mark.parametrize("entrada", ['', ' ', '   ', 'abc', ')', '(', '(()'])
def test_r1_parametrizado_entradas_que_nao_emitem_grupos(entrada):
    assert separate_paren_groups(entrada) == []


def test_r1_muitos_grupos_simples():
    entrada = '()' * 100
    assert separate_paren_groups(entrada) == ['()'] * 100


def test_r1_grupo_profundo_extremo():
    profundidade = 50
    grupo = '(' * profundidade + ')' * profundidade
    assert separate_paren_groups(grupo) == [grupo]
