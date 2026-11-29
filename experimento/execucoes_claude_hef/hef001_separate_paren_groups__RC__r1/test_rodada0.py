import pytest
from alvo import separate_paren_groups


# ---------------------------------------------------------------------------
# R1 — Separação de grupos balanceados de parênteses, ignorando espaços.
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo literal da especificação original do HumanEval.
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


def test_r1_string_vazia_retorna_lista_vazia():
    # Caminho: laço não executa; retorno da lista inicial vazia.
    assert separate_paren_groups('') == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    # Espaços são ignorados: nenhum caractere de interesse.
    assert separate_paren_groups('     ') == []


def test_r1_um_unico_par_sem_espacos():
    # Limite inferior de profundidade: um grupo mínimo.
    assert separate_paren_groups('()') == ['()']


def test_r1_um_unico_par_com_espacos_internos():
    assert separate_paren_groups('(   )') == ['()']


def test_r1_um_unico_grupo_aninhado():
    # Profundidade maior que 1 sem separação em múltiplos grupos.
    assert separate_paren_groups('(())') == ['(())']


def test_r1_um_unico_grupo_aninhado_com_espacos():
    assert separate_paren_groups('( ( ) )') == ['(())']


def test_r1_grupos_consecutivos_sem_espacos():
    assert separate_paren_groups('()()') == ['()', '()']


def test_r1_grupos_consecutivos_com_espacos():
    assert separate_paren_groups('() () ()') == ['()', '()', '()']


def test_r1_grupos_de_profundidades_diferentes():
    assert separate_paren_groups('() (()) ((()))') == ['()', '(())', '((()))']


def test_r1_grupo_com_multiplos_filhos_internos():
    # Um grupo cujo profundidade volta a zero só no fim.
    assert separate_paren_groups('(()())') == ['(()())']


def test_r1_grupo_profundo_com_multiplos_filhos():
    assert separate_paren_groups('((()())(()))') == ['((()())(()))']


def test_r1_espacos_entre_parenteses_de_grupos_distintos():
    assert separate_paren_groups('(  )   (   )') == ['()', '()']


def test_r1_espacos_no_meio_de_grupo_aninhado_sao_removidos():
    assert separate_paren_groups('(( )( ))') == ['(()())']


def test_r1_tabs_e_quebras_de_linha_nao_sao_parenteses_e_sao_ignorados():
    # Caractere que não é '(' nem ')' não altera profundidade nem é acrescentado.
    assert separate_paren_groups('(\t)\n(())') == ['()', '(())']


def test_r1_mistura_de_grupos_simples_e_aninhados():
    assert separate_paren_groups('(()) () (()()) ()') == ['(())', '()', '(()())', '()']


# ---------------------------------------------------------------------------
# R1 (fronteira de profundidade) — ramos de `current_depth` e de `== 0`.
# ---------------------------------------------------------------------------

def test_r1_profundidade_sobe_e_nao_fecha_grupo_sem_retorno_a_zero():
    # Só abertura: depth nunca volta a zero, nenhum grupo é emitido.
    assert separate_paren_groups('(((') == []


def test_r1_profundidade_nunca_chega_a_zero_grupo_incompleto_nao_e_emitido():
    # Grupo aberto e nunca fechado não aparece no resultado.
    assert separate_paren_groups('(()') == []




def test_r1_fechamento_sem_abertura_gera_profundidade_negativa_e_nao_emite():
    # Comportamento atual: ')' com depth 0 vira -1; "== 0" nunca dispara
    # e nada é emitido. Fixado como está.
    assert separate_paren_groups(')') == []


def test_r1_fechamento_extra_apos_grupo_valido_nao_emite_mais_grupos():
    # '()' emite '()'; ')' extra leva depth a -1, nenhum novo grupo.
    assert separate_paren_groups('())') == ['()']


def test_r1_fechamento_extra_depois_de_multiplos_grupos():
    assert separate_paren_groups('()()))') == ['()', '()']


def test_r1_profundidade_negativa_seguida_de_abertura_nao_zera_corretamente():
    # Depth: -1 após ')', depois '(' -> 0 imediatamente antes de ')' final.
    # Esse ')' final leva depth a -1 de novo, nenhum grupo emitido.
    assert separate_paren_groups(')(') == []


def test_r1_profundidade_negativa_recupera_para_zero_e_emite_grupo():
    # Depth: -1, 0 ao abrir '(' ... o código só verifica == 0 após ')'.
    # Sequência ')()' : -1, 0 (no '('), depois ')' -> -1. Sem emissão.
    assert separate_paren_groups(')()') == []


def test_r1_profundidade_negativa_com_pares_depois_de_um_extra():
    # ')' leva a -1; '(()' abre até 1 e volta a 0 no segundo ')'? Não:
    # depth -1 -> 0 -> 1 -> 0 ; no último ')' depth 0 => emite.
    # Caracteres: ')' '(' ')' -> -1,0,-1 ; aqui valida o comportamento exato.
    assert separate_paren_groups(')()(') == []


def test_r1_depth_zero_apos_ramo_negativo_emite_grupo_seguinte():
    # ')' -> -1 ; '(' -> 0 ; ')' -> -1 ... precisa de '(' extra para zerar.
    # ')(()' : -1, 0, 1, 0 -> no último ')' depth 0 => emite '(()' ? Não:
    # o acumulador contém apenas os caracteres a partir do primeiro '(' com
    # depth subindo; o ')' inicial já foi anexado? Não: ')' com depth -1
    # ainda é anexado ao current_string. Resultado fixado abaixo.
    assert separate_paren_groups(')(()') == [')(()']


# ---------------------------------------------------------------------------
# R1 — Caracteres inválidos (não-parênteses, não-espaço) são tratados como
# no código atual: ignorados pela lógica de profundidade, mas NÃO removidos.
# ---------------------------------------------------------------------------



def test_r1_letra_entre_grupos_completos_nao_entra_no_resultado():
    assert separate_paren_groups('()a()') == ['()', '()']






def test_r1_entrada_so_com_caracteres_invalidos_retorna_vazia():
    assert separate_paren_groups('abc123!@#') == []


# ---------------------------------------------------------------------------
# R1 — Entrada inválida do tipo: não tratada explicitamente pelo código.
# Fixa o comportamento atual (TypeError natural do Python para None).
# ---------------------------------------------------------------------------

def test_r1_none_levanta_type_error():
    # Iterar sobre None levanta TypeError: comportamento atual.
    with pytest.raises(TypeError):
        separate_paren_groups(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        separate_paren_groups(123)


# ---------------------------------------------------------------------------
# R1 — Retorno: tipo e ausência de efeitos colaterais na entrada.
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista_de_strings():
    resultado = separate_paren_groups('() (())')
    assert isinstance(resultado, list)
    assert all(isinstance(g, str) for g in resultado)


def test_r1_chamadas_sucessivas_nao_compartilham_estado():
    # Variáveis locais: duas chamadas independentes devem dar o mesmo resultado.
    entrada = '(()) ()'
    assert separate_paren_groups(entrada) == ['(())', '()']
    assert separate_paren_groups(entrada) == ['(())', '()']


def test_r1_entrada_original_nao_e_modificada():
    # Strings são imutáveis em Python; garante-se que o resultado não depende de mutação.
    entrada = '( ) (())'
    antes = entrada
    separate_paren_groups(entrada)
    assert entrada == antes
