import pytest
from alvo import separate_paren_groups


# R1 — Separação de grupos balanceados, ignorando espaços

def test_r1_exemplo_da_docstring():
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


def test_r1_string_vazia_retorna_lista_vazia():
    assert separate_paren_groups('') == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert separate_paren_groups('     ') == []


def test_r1_grupo_unico_simples():
    assert separate_paren_groups('()') == ['()']


def test_r1_grupo_unico_com_espacos_internos_removidos():
    assert separate_paren_groups('( )') == ['()']


def test_r1_grupo_unico_aninhado_profundo():
    assert separate_paren_groups('((()))') == ['((()))']


def test_r1_grupos_adjacentes_sem_espaco():
    assert separate_paren_groups('()()') == ['()', '()']


def test_r1_grupos_adjacentes_com_espacos():
    assert separate_paren_groups('() ()') == ['()', '()']


def test_r1_espacos_no_inicio_e_no_fim_sao_ignorados():
    assert separate_paren_groups('   () (())   ') == ['()', '(())']


def test_r1_espacos_multiplos_entre_grupos():
    assert separate_paren_groups('()     (())') == ['()', '(())']


def test_r1_tabs_e_quebras_de_linha_nao_sao_ignorados_e_geram_caracteres():
    # Comportamento atual: apenas ' ' é ignorado; outros caracteres de espaço
    # não são parênteses e são simplesmente descartados pelo laço.
    assert separate_paren_groups('(\t)') == ['()']
    assert separate_paren_groups('(\n)') == ['()']


# R1 / caminhos de controle — branch '(' do if

def test_caminho_abre_parenteses_incrementa_profundidade():
    # Um único '(' não fecha grupo: nada é retornado.
    assert separate_paren_groups('(') == []


def test_caminho_abre_parenteses_sem_fechamento_nao_gera_resultado_parcial():
    assert separate_paren_groups('((') == []


def test_caminho_abre_seguido_de_fechamento_parcial_fecha_so_no_zero():
    # '(()' tem profundidade final 1: o grupo não é emitido.
    assert separate_paren_groups('(()') == []


# Branch ')' do elif e condição current_depth == 0 (valor-limite)

def test_limite_fechamento_leva_profundidade_a_zero_emite_grupo():
    assert separate_paren_groups('()') == ['()']


def test_limite_fechamento_sem_zerar_nao_emite_grupo():
    # Após '(()' a profundidade é 1, não 0.
    assert separate_paren_groups('(()') == []


def test_limite_fechamento_zera_apenas_no_ultimo_nivel_de_aninhamento():
    assert separate_paren_groups('(()())') == ['(()())']


def test_limite_profundidade_zero_apos_grupo_reinicia_acumulador():
    assert separate_paren_groups('()(())') == ['()', '(())']


# Caminho de caracteres ignorados (nem '(' nem ')')

def test_caracteres_nao_parenteses_sao_descartados():
    assert separate_paren_groups('a(b)c') == ['()']


def test_caracteres_nao_parenteses_entre_grupos_sao_descartados():
    assert separate_paren_groups('(x)(y)') == ['()', '()']


def test_apenas_caracteres_nao_parenteses_retorna_lista_vazia():
    assert separate_paren_groups('abc123') == []


# R1 — Grupos não aninhados entre si (a especificação assume grupos balanceados;
# testamos o comportamento atual frente a entradas com fechamento sem abertura)

def test_r1_fechamento_sem_abertura_gera_profundidade_negativa_sem_emitir():
    # Profundidade vai para -1 e nunca retorna a 0: nada é emitido.
    assert separate_paren_groups(')') == []


def test_r1_fechamento_sem_abertura_seguido_de_grupo_valido():
    # Com ')' inicial, profundidade fica em -1; '()' leva a -1 -> nunca zera.
    assert separate_paren_groups(')()') == []


def test_r1_profundidade_negativa_nao_emite_grupos_posteriores():
    assert separate_paren_groups('())') == ['()']


# Entradas inválidas e não balanceadas

def test_entrada_nao_balanceada_com_fechamento_extra_apos_grupo():
    assert separate_paren_groups('()))') == ['()']


def test_entrada_nao_balanceada_sobra_abertura_no_final():
    assert separate_paren_groups('()(') == ['()']


def test_entrada_com_none_levanta_type_error():
    with pytest.raises(TypeError):
        separate_paren_groups(None)


def test_entrada_nao_string_levanta_type_error():
    with pytest.raises(TypeError):
        separate_paren_groups(123)


# Grande volume e estrutura profunda

def test_muitos_grupos_consecutivos():
    entrada = '()' * 100
    assert separate_paren_groups(entrada) == ['()'] * 100


def test_aninhamento_profundo_unico_grupo():
    entrada = '(' * 50 + ')' * 50
    assert separate_paren_groups(entrada) == ['(' * 50 + ')' * 50]
