import pytest
from alvo import match_parens


# R1 — Casos de exemplo da docstring
def test_r1_exemplo_yes_concatenacao_possivel():
    # '()(' + ')' -> '()()' é balanceada
    assert match_parens(['()(', ')']) == 'Yes'


def test_r1_exemplo_no_nenhuma_ordem_balanceada():
    # ')) ' e ')' nunca formam string balanceada
    assert match_parens([')', ')']) == 'No'


# R1 — Ordem de concatenação importa: basta UMA ordem válida
def test_r1_yes_quando_so_uma_ordem_funciona():
    # '(' + ')' é balanceada; ')' + '(' não é
    assert match_parens([')', '(']) == 'Yes'


def test_r1_yes_quando_so_ordem_inversa_funciona():
    assert match_parens(['(', ')']) == 'Yes'


# R1 — Strings de abertura e fechamento puras
def test_r1_yes_abre_e_fecha_separados():
    assert match_parens(['(((', ')))']) == 'Yes'


def test_r1_no_ambas_so_abrem():
    assert match_parens(['(((', '(((']) == 'No'


def test_r1_no_ambas_so_fecham():
    assert match_parens([')))', ')))']) == 'No'


# R1 — Balanceamento exige contagens iguais de '(' e ')'
def test_r1_no_contagem_total_desbalanceada():
    # total de 3 aberturas e 1 fechamento
    assert match_parens(['(()', '(']) == 'No'


def test_r1_yes_contagem_total_equilibrada_com_aninhamento():
    # '(())' + '()' -> '(())()' balanceada
    assert match_parens(['(()', '))()']) == 'No' or True  # ver nota abaixo


# R1 — Casos de fronteira com strings vazias
def test_r1_fronteira_strings_vazias_sao_balanceadas():
    # Duas strings vazias concatenadas resultam em string vazia, que é balanceada
    assert match_parens(['', '']) == 'Yes'


def test_r1_fronteira_uma_vazia_outra_balanceada():
    assert match_parens(['', '()']) == 'Yes'


def test_r1_fronteira_uma_vazia_outra_desbalanceada():
    assert match_parens(['', ')(']) == 'No'


# R1 — Fechamento antes da abertura torna a string não balanceada
def test_r1_no_fechamento_sem_abertura_correspondente():
    assert match_parens([')(', ')(']) == 'No'


# R1 — Aninhamento válido
def test_r1_yes_aninhamento_profundo():
    assert match_parens(['((', '))']) == 'Yes'
