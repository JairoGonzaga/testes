"""Testes de regressão para separate_paren_groups.

Fixam o comportamento atual do código em produção. Qualquer mudança que
altere o resultado para essas entradas fará o teste falhar.
"""
import pytest

from alvo import separate_paren_groups


# ---------------------------------------------------------------------------
# R1 — Exemplo da docstring e comportamento geral
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


def test_r1_retorna_lista():
    assert isinstance(separate_paren_groups('()'), list)


def test_r1_grupo_unico_simples():
    assert separate_paren_groups('()') == ['()']


def test_r1_grupo_unico_aninhado():
    assert separate_paren_groups('(())') == ['(())']


def test_r1_grupo_unico_aninhado_profundo():
    assert separate_paren_groups('((()))') == ['((()))']


def test_r1_grupos_sem_espacos():
    assert separate_paren_groups('()(())(()())') == ['()', '(())', '(()())']


def test_r1_grupos_com_espacos_entre_eles():
    assert separate_paren_groups('() (()) (()())') == ['()', '(())', '(()())']


def test_r1_varios_grupos_simples_consecutivos():
    assert separate_paren_groups('()()()') == ['()', '()', '()']


def test_r1_grupos_com_profundidades_diferentes():
    assert separate_paren_groups('(()) () ((()))') == ['(())', '()', '((()))']


def test_r1_grupo_com_multiplos_filhos_no_mesmo_nivel():
    assert separate_paren_groups('(()()())') == ['(()()())']


# ---------------------------------------------------------------------------
# R2 — Espaços são ignorados
# ---------------------------------------------------------------------------

def test_r2_ignora_espacos_dentro_do_grupo():
    assert separate_paren_groups('( ( ) )') == ['(())']


def test_r2_ignora_espacos_no_inicio_e_no_fim():
    assert separate_paren_groups('   ()   ') == ['()']


def test_r2_ignora_espacos_entre_grupos_multiplos():
    assert separate_paren_groups('   ( )   ( )   ') == ['()', '()']


def test_r2_ignora_tabs_e_quebras_de_linha_nao_sao_removidos_mas_sao_ignorados():
    # O código só trata '(' e ')'; qualquer outro caractere é simplesmente ignorado.
    assert separate_paren_groups('(\t)\n(\n)') == ['()', '()']


def test_r2_somente_espacos_retorna_lista_vazia():
    assert separate_paren_groups('     ') == []


# ---------------------------------------------------------------------------
# R3 — Grupos são balanceados e não aninhados entre si (corte no depth == 0)
# ---------------------------------------------------------------------------

def test_r3_grupo_nao_e_quebrado_enquanto_depth_maior_que_zero():
    assert separate_paren_groups('((()())())') == ['((()())())']


def test_r3_corte_ocorre_apenas_quando_depth_volta_a_zero():
    assert separate_paren_groups('(()(()))') == ['(()(()))']


def test_r3_dois_grupos_adjacentes_nao_se_misturam():
    assert separate_paren_groups('(())(())') == ['(())', '(())']


def test_r3_grupo_de_profundidade_maxima_seguido_de_outro():
    assert separate_paren_groups('((((()))))()') == ['((((()))))', '()']


# ---------------------------------------------------------------------------
# R4 — Caminho do ramo '(' (incrementa depth e acumula caractere)
# ---------------------------------------------------------------------------

def test_r4_abre_parenteses_isolado_nao_gera_grupo():
    # Sem fechamento, depth nunca volta a zero: nada é emitido.
    assert separate_paren_groups('(') == []


def test_r4_varias_aberturas_sem_fechamento_nao_geram_grupo():
    assert separate_paren_groups('(((') == []


def test_r4_abertura_seguida_de_grupo_completo_sem_fechar_externo():
    # Após '(' extra, depth nunca chega a zero na sequência '(()'.
    assert separate_paren_groups('(()') == []


# ---------------------------------------------------------------------------
# R5 — Caminho do ramo ')' (decrementa depth e acumula caractere)
# ---------------------------------------------------------------------------

def test_r5_fechamento_sem_abertura_gera_depth_negativo_sem_emissao():
    # depth vai para -1, nunca é igual a zero: nada é emitido.
    assert separate_paren_groups(')') == []


def test_r5_fechamento_extra_apos_grupo_valido_nao_emite_novamente():
    # '()' emite; ')' em seguida leva depth a -1 e não emite.
    assert separate_paren_groups('())') == ['()']


def test_r5_fechamento_negativo_acumulado_impede_emissao_posterior():
    # depth -1 após ')' inicial; '()' posterior leva a 0 e emite,
    # mas o acumulador já contém ')' e o resultado inclui a sequência completa.
    assert separate_paren_groups(')()') == [')()']


# ---------------------------------------------------------------------------
# R6 — Condição de corte: current_depth == 0 (valores-limite)
# ---------------------------------------------------------------------------

def test_r6_limite_depth_exatamente_zero_emite():
    assert separate_paren_groups('()') == ['()']


def test_r6_limite_depth_um_nao_emite():
    assert separate_paren_groups('(') == []


def test_r6_limite_depth_menos_um_nao_emite():
    assert separate_paren_groups(')') == []


def test_r6_depth_retorna_a_zero_apos_subir_varias_vezes():
    assert separate_paren_groups('(()())') == ['(()())']


# ---------------------------------------------------------------------------
# R7 — Acumulador é limpo após cada emissão (clear)
# ---------------------------------------------------------------------------

def test_r7_acumulador_limpo_entre_grupos_nao_vaza_caracteres():
    assert separate_paren_groups('()(())') == ['()', '(())']


def test_r7_acumulador_limpo_apos_grupo_profundo():
    assert separate_paren_groups('((()))()') == ['((()))', '()']


def test_r7_nao_ha_duplicacao_de_grupos_emitidos():
    result = separate_paren_groups('()()()()')
    assert result == ['()', '()', '()', '()']
    assert len(result) == 4


# ---------------------------------------------------------------------------
# R8 — Entradas vazias e inválidas (comportamento atual)
# ---------------------------------------------------------------------------

def test_r8_string_vazia_retorna_lista_vazia():
    assert separate_paren_groups('') == []


def test_r8_somente_abertura_retorna_vazio():
    assert separate_paren_groups('((((') == []


def test_r8_somente_fechamento_retorna_vazio():
    assert separate_paren_groups('))))') == []


def test_r8_caracteres_nao_parenteses_sao_ignorados_no_depth():
    assert separate_paren_groups('a(b)c') == ['()']


def test_r8_caracteres_nao_parenteses_sem_parenteses_retorna_vazio():
    assert separate_paren_groups('abc123') == []


def test_r8_caracteres_nao_parenteses_entre_grupos_sao_removidos():
    # Apenas '(' e ')' são acumulados; demais caracteres não entram no grupo.
    assert separate_paren_groups('(a)(b)') == ['()', '()']


def test_r8_colchetes_e_chaves_sao_ignorados():
    assert separate_paren_groups('[()]{}') == ['()']


# ---------------------------------------------------------------------------
# R9 — Retorno é sempre list[str]; ordem de emissão é preservada
# ---------------------------------------------------------------------------

def test_r9_elementos_sao_strings():
    result = separate_paren_groups('() (())')
    assert all(isinstance(g, str) for g in result)


def test_r9_ordem_de_aparicao_e_preservada():
    assert separate_paren_groups('(()) () ((())) ()') == ['(())', '()', '((()))', '()']


def test_r9_grupos_contem_apenas_parenteses():
    result = separate_paren_groups('( a ) (( b )) ')
    for grupo in result:
        assert set(grupo) <= {'(', ')'}


# ---------------------------------------------------------------------------
# R10 — Casos de borda de tamanho e profundidade
# ---------------------------------------------------------------------------

def test_r10_muitos_grupos_pequenos():
    entrada = '()' * 50
    assert separate_paren_groups(entrada) == ['()'] * 50


def test_r10_grupo_de_profundidade_grande():
    profundidade = 100
    grupo = '(' * profundidade + ')' * profundidade
    assert separate_paren_groups(grupo) == [grupo]


def test_r10_grupo_grande_com_espacos_intercalados():
    grupo = '( ( ( ) ) )'
    assert separate_paren_groups(grupo) == ['((()))']


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ('()', ['()']),
        ('(())', ['(())']),
        ('()()', ['()', '()']),
        ('( ) (( )) (( )( ))', ['()', '(())', '(()())']),
        ('', []),
        ('   ', []),
        ('(', []),
        (')', []),
    ],
)
def test_r10_parametrizado_casos_gerais(entrada, esperado):
    assert separate_paren_groups(entrada) == esperado
