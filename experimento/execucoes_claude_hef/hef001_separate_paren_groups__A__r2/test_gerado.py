import pytest
from alvo import separate_paren_groups


# R1 — Separação de grupos balanceados de parênteses, ignorando espaços.

def test_r1_exemplo_da_docstring():
    # Exemplo literal da especificação.
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


def test_r1_um_unico_grupo_simples():
    assert separate_paren_groups('()') == ['()']


def test_r1_um_unico_grupo_aninhado():
    assert separate_paren_groups('(())') == ['(())']


def test_r1_grupos_sem_espacos_entre_eles():
    assert separate_paren_groups('()(())') == ['()', '(())']


def test_r1_grupos_com_espacos_entre_eles():
    assert separate_paren_groups('() (())') == ['()', '(())']


def test_r1_ignora_espacos_dentro_dos_grupos():
    # Espaços internos a um grupo devem ser removidos do resultado.
    assert separate_paren_groups('( ( ) )') == ['(())']


def test_r1_ignora_espacos_no_inicio_e_no_fim():
    assert separate_paren_groups('   () (())   ') == ['()', '(())']


def test_r1_grupos_separados_sao_balanceados_e_nao_aninhados_entre_si():
    # Cada grupo retornado deve estar balanceado e um não deve conter o outro.
    resultado = separate_paren_groups('(()()) ((())) () ((())()())')
    assert resultado == ['(()())', '((()))', '()', '((())()())']
    for grupo in resultado:
        assert grupo.count('(') == grupo.count(')')


def test_r1_grupos_sequenciais_de_mesmo_tipo():
    assert separate_paren_groups('() () ()') == ['()', '()', '()']


def test_r1_grupos_com_profundidade_maior():
    assert separate_paren_groups('((()))') == ['((()))']
    assert separate_paren_groups('(((()))) ()') == ['(((())))', '()']


# R1 — Valores-limite: entrada vazia ou somente espaços.

def test_r1_entrada_vazia_retorna_lista_vazia():
    assert separate_paren_groups('') == []


def test_r1_entrada_somente_espacos_retorna_lista_vazia():
    assert separate_paren_groups('     ') == []
