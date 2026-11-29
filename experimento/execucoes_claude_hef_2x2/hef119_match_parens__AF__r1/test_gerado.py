import pytest
from alvo import match_parens


# R1 — Exemplos da docstring

def test_r1_exemplo_docstring_yes():
    # '()(' + ')' -> '()()' é balanceada
    assert match_parens(['()(', ')']) == 'Yes'


def test_r1_exemplo_docstring_no():
    # ')' + ')' e ')' + ')' nunca ficam balanceadas
    assert match_parens([')', ')']) == 'No'


# R1 — Possibilidade de concatenar em qualquer ordem

def test_r1_ordem_invertida_torna_boa():
    # '(' + '()' -> '(()' não é boa, mas '()' + '(' também não;
    # usar um caso em que apenas a ordem inversa funciona:
    # ')' + '()' não serve, '()' + ')' é '())' ruim; ')(' é ruim.
    # Caso válido: ')(' + '()' ... testar com par que só funciona invertido:
    # '((' e '))' -> '(())' balanceada somente se '((' vem antes de '))'
    assert match_parens(['))', '((']) == 'Yes'


def test_r1_ordem_original_torna_boa():
    assert match_parens(['((', '))']) == 'Yes'


def test_r1_somente_uma_ordem_possivel_resulta_boa():
    # '())' + '(' -> '())(' ruim; '(' + '())' -> '(())' boa
    assert match_parens(['())', '(']) == 'Yes'


# R1 — Retorno 'No' quando nenhuma ordem resulta em string boa

def test_r1_nenhuma_ordem_resulta_boa():
    # '(' + '(' -> '((' ; '((' nunca balanceada
    assert match_parens(['(', '(']) == 'No'


def test_r1_nenhuma_ordem_resulta_boa_fechamentos():
    assert match_parens([')', ')']) == 'No'


# R1 — Strings de caracteres com balanceamento individual

def test_r1_ambas_strings_balanceadas_sozinhas():
    # '()' + '()' -> '()()' boa
    assert match_parens(['()', '()']) == 'Yes'


def test_r1_ambas_strings_vazias_resultado_boa():
    # Concatenação de strings vazias é a string vazia, considerada boa
    assert match_parens(['', '']) == 'Yes'


def test_r1_uma_vazia_e_outra_balanceada():
    assert match_parens(['', '(())']) == 'Yes'


def test_r1_uma_vazia_e_outra_desbalanceada():
    assert match_parens(['', '(()']) == 'No'


# R1 — Valores-limite de tamanho

def test_r1_limite_strings_de_um_caractere_yes():
    assert match_parens(['(', ')']) == 'Yes'


def test_r1_limite_strings_de_um_caractere_no():
    assert match_parens(['(', '(']) == 'No'
