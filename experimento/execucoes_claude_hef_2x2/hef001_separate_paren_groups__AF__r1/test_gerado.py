```python
import pytest
from alvo import separate_paren_groups


# R1 — Separação de grupos balanceados, ignorando espaços

def test_r1_exemplo_da_docstring():
    # Verifica o exemplo oficial da especificação
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


def test_r1_grupo_unico_simples():
    # Um único grupo balanceado deve ser retornado como lista de um elemento
    assert separate_paren_groups('()') == ['()']


def test_r1_grupo_unico_aninhado():
    # Um grupo aninhado é um único grupo, não deve ser dividido
    assert separate_paren_groups('((()))') == ['((()))']


def test_r1_multiplos_grupos_sem_espacos():
    # Grupos consecutivos sem espaços devem ser separados corretamente
    assert separate_paren_groups('()(())') == ['()', '(())']


def test_r1_ignora_espacos_internos_do_grupo():
    # Espaços dentro de um grupo devem ser removidos do resultado
    assert separate_paren_groups('( ( ) )') == ['(())']


def test_r1_ignora_espacos_entre_grupos():
    # Espaços entre grupos não devem gerar elementos extras
    assert separate_paren_groups('()    ()') == ['()', '()']


def test_r1_ignora_espacos_no_inicio_e_fim():
    # Espaços nas bordas da string devem ser ignorados
    assert separate_paren_groups('   (())   ') == ['(())']


def test_r1_grupos_nao_aninhados_entre_si():
    # Cada grupo de topo deve ser um elemento separado da lista
    assert separate_paren_groups('(()) ()') == ['(())', '()']


def test_r1_grupo_complexo_com_varios_niveis():
    # Grupos com múltiplos níveis de aninhamento devem ser preservados inteiros
    assert separate_paren_groups('((()())(()))') == ['((()())(()))']


# Fronteiras

def test_r1_string_vazia_retorna_lista_vazia():
    # Sem grupos, o resultado deve ser uma lista vazia
    assert separate_paren_groups('') == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    # Uma string composta só de espaços não contém grupos
    assert separate_paren_groups('     ') == []


def test_r1_grupos_de_tamanho_minimo_sem_espacos():
    # Menor grupo balanceado possível repetido sem separadores
    assert separate_paren_groups('()()()') == ['()', '()', '()']


def test_r1_muitos_grupos_com_espacos_variados():
    # Robustez com múltiplos grupos e espaçamento irregular
    entrada = ' ( )  ( ( ) )   (( )( ))  '
    assert separate_paren_groups(entrada) == ['()', '(())', '(()())']
