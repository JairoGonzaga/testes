import pytest
from alvo import match_parens


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_yes():
    assert match_parens(['()(', ')']) == 'Yes'


def test_r1_exemplo_docstring_no():
    assert match_parens([')', ')']) == 'No'


# ---------------------------------------------------------------------------
# R1 - Caminho: check() retorna True quando val == 0 ao final (balanceado)
# ---------------------------------------------------------------------------

def test_r1_check_balanceado_concatenacao_direta_yes():
    # S1 = '(' + ')' = '()' -> balanceado
    assert match_parens(['(', ')']) == 'Yes'


def test_r1_check_balanceado_somente_pela_ordem_invertida_yes():
    # S1 = ')(' -> val < 0 -> False; S2 = '()' -> True
    assert match_parens([')', '(']) == 'Yes'


def test_r1_ambas_ordens_balanceadas_yes():
    # S1 = '()()' e S2 = '()()' -> ambas válidas
    assert match_parens(['()', '()']) == 'Yes'


# ---------------------------------------------------------------------------
# R1 - Caminho: check() retorna False por val < 0 (fechamento antes da abertura)
# ---------------------------------------------------------------------------

def test_r1_check_val_negativo_no():
    # S1 = '())' -> val fica negativo; S2 = '())' -> idem
    assert match_parens(['())', '']) == 'No'


def test_r1_check_val_negativo_no_com_vazio_na_segunda():
    assert match_parens([')', '']) == 'No'


# ---------------------------------------------------------------------------
# R1 - Caminho: check() retorna False por val != 0 ao final (abertura sobrando)
# ---------------------------------------------------------------------------

def test_r1_check_abertura_sobrando_no():
    assert match_parens(['(', '']) == 'No'


def test_r1_check_abertura_sobrando_multipla_no():
    assert match_parens(['((', ')']) == 'No'


# ---------------------------------------------------------------------------
# R1 - Caminho: valor-limite val == 0 vs val < 0 vs val > 0 ao final
# ---------------------------------------------------------------------------

def test_r1_limite_val_zero_exatamente_yes():
    assert match_parens(['(()', ')']) == 'Yes'


def test_r1_limite_val_um_acima_de_zero_no():
    assert match_parens(['(()', '']) == 'No'




# ---------------------------------------------------------------------------
# R1 - Caminho: val < 0 exatamente no limite (primeiro caractere ')')
# ---------------------------------------------------------------------------

def test_r1_limite_primeiro_char_fechamento_com_s2_valida_yes():
    # S1 = ')()' -> val = -1 cedo -> False; S2 = '()' + ')' -> ...
    # S2 = '()' + ')' = '())' ... usar par que só funcione pela ordem invertida
    assert match_parens([')(', '']) == 'No'


def test_r1_limite_val_zero_no_meio_nao_invalida_yes():
    # '()' seguido de '()' -> val volta a zero várias vezes, nunca negativo
    assert match_parens(['()', '()']) == 'Yes'


def test_r1_limite_val_negativo_logo_apos_zero_no():
    # '()' + ')' -> val chega a -1 após zero
    assert match_parens(['())', '']) == 'No'


# ---------------------------------------------------------------------------
# R1 - Caminho: ramo '(' (incremento) e ramo else (decremento)
# ---------------------------------------------------------------------------



def test_r1_ramo_fechamento_apenas_no():
    assert match_parens([')', '']) == 'No'


def test_r1_ramo_mistura_yes():
    assert match_parens(['(()', ')']) == 'Yes'


# ---------------------------------------------------------------------------
# R1 - Caminho: lista vazia de strings
# ---------------------------------------------------------------------------

def test_r1_ambas_strings_vazias_yes():
    # S1 = '' e S2 = '' -> val == 0 -> True
    assert match_parens(['', '']) == 'Yes'


def test_r1_primeira_vazia_segunda_balanceada_yes():
    assert match_parens(['', '()']) == 'Yes'


def test_r1_primeira_balanceada_segunda_vazia_yes():
    assert match_parens(['()', '']) == 'Yes'


# ---------------------------------------------------------------------------
# R1 - Entradas com comprimentos assimétricos
# ---------------------------------------------------------------------------



def test_r1_comprimentos_assimetricos_no():
    assert match_parens(['(((', ')']) == 'No'


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas tratadas pelo código (não há validação explícita)
# ---------------------------------------------------------------------------

def test_r1_lista_com_um_elemento_levanta_indexerror():
    # lst[1] não existe -> IndexError
    with pytest.raises(IndexError):
        match_parens(['()'])


def test_r1_lista_vazia_levanta_indexerror():
    with pytest.raises(IndexError):
        match_parens([])


def test_r1_lista_com_tres_elementos_ignora_terceiro():
    # Só lst[0] e lst[1] são usados
    assert match_parens(['(', ')', '(']) == 'Yes'


def test_r1_caractere_nao_parentese_tratado_como_fechamento_no():
    # Qualquer caractere diferente de '(' decrementa val
    assert match_parens(['a', '']) == 'No'


def test_r1_caractere_nao_parentese_tratado_como_fechamento_yes():
    # 'x' decrementa; com '(' compensando, val zera
    assert match_parens(['(x', '']) == 'Yes'
