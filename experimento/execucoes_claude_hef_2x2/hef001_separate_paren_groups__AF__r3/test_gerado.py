import pytest
from alvo import separate_paren_groups


# R1 — Separação de grupos balanceados, ignorando espaços

def test_r1_exemplo_da_docstring():
    # R1: exemplo oficial da especificação
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


def test_r1_grupo_unico_simples():
    # R1: um único grupo balanceado é retornado como lista de um elemento
    assert separate_paren_groups('()') == ['()']


def test_r1_grupo_unico_aninhado():
    # R1: grupo aninhado único permanece inteiro, sem ser dividido
    assert separate_paren_groups('((()))') == ['((()))']


def test_r1_grupos_sem_espacos():
    # R1: grupos sem espaços são separados corretamente
    assert separate_paren_groups('()(())') == ['()', '(())']


def test_r1_grupos_com_espacos_variados():
    # R1: espaços em qualquer posição são ignorados
    assert separate_paren_groups('  ( ( ) )   ()  ') == ['(())', '()']


def test_r1_grupos_nao_aninhados_entre_si():
    # R1: grupos separados não devem ficar aninhados uns dentro dos outros
    assert separate_paren_groups('() () ()') == ['()', '()', '()']


def test_r1_grupo_profundamente_aninhado_preservado():
    # R1: a estrutura interna de um grupo é preservada integralmente
    assert separate_paren_groups('(()(()))') == ['(()(()))']


# Valores-limite

def test_r1_entrada_vazia_retorna_lista_vazia():
    # R1 (limite): string vazia não contém grupos
    assert separate_paren_groups('') == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    # R1 (limite): somente espaços equivalem a entrada sem grupos
    assert separate_paren_groups('     ') == []


def test_r1_grupo_minimo_repetido():
    # R1 (limite): grupos mínimos consecutivos
    assert separate_paren_groups('()()()()') == ['()', '()', '()', '()']


def test_r1_grupo_aninhado_seguido_de_simples():
    # R1: grupo aninhado seguido de grupo simples
    assert separate_paren_groups('(()) ()') == ['(())', '()']


def test_r1_grupo_simples_seguido_de_aninhado():
    # R1: grupo simples seguido de grupo aninhado
    assert separate_paren_groups('() (())') == ['()', '(())']
