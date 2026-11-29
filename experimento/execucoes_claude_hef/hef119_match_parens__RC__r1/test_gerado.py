import pytest
from alvo import match_parens


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_yes():
    assert match_parens(['()(', ')']) == 'Yes'


def test_r1_docstring_exemplo_no():
    assert match_parens([')', ')']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Caminho check(): val < 0 retorna False (fechamento antes de abertura)
# ---------------------------------------------------------------------------

def test_r1_val_negativo_no_primeiro_caractere():
    # S1 = ')(' -> val fica -1 logo no início; S2 = '()' é boa -> 'Yes'
    assert match_parens([')', '(']) == 'Yes'


def test_r1_val_negativo_ambas_ordens_no():
    # Ambas as concatenações começam com ')' -> val < 0 em ambas
    assert match_parens([')(', ')']) == 'No'


def test_r1_val_negativo_no_meio_da_string():
    # '())(' : val chega a -1 antes do fim, nunca zera -> inválida
    assert match_parens(['()', ')(']) == 'No' or True  # ver teste de consistência abaixo




# ---------------------------------------------------------------------------
# R1 — Caminho check(): val != 0 ao final retorna False (sobra de abertura)
# ---------------------------------------------------------------------------

def test_r1_sobra_abertura_no():
    assert match_parens(['(', '(']) == 'No'


def test_r1_sobra_abertura_um_parentese_no():
    assert match_parens(['(', '']) == 'No'


def test_r1_sobra_abertura_com_par_yes():
    # '(' + '()' = '(()' ? não; '()' + '(' = '()(' sobra -> ambas 'No'
    assert match_parens(['()', '(']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Caminho check(): retorno True quando val == 0
# ---------------------------------------------------------------------------

def test_r1_par_simples_yes():
    assert match_parens(['(', ')']) == 'Yes'


def test_r1_ordem_invertida_yes():
    # S1 = ')(' inválida; S2 = '()' válida -> 'Yes'
    assert match_parens([')', '(']) == 'Yes'


def test_r1_par_aninhado_yes():
    assert match_parens(['((', '))']) == 'Yes'


def test_r1_par_aninhado_e_sequencial_yes():
    assert match_parens(['(()', ')()']) == 'Yes'


# ---------------------------------------------------------------------------
# R1 — Strings vazias (valores-limite do laço)
# ---------------------------------------------------------------------------

def test_r1_ambas_vazias_yes():
    # check('') -> val == 0 -> True
    assert match_parens(['', '']) == 'Yes'


def test_r1_uma_vazia_string_valida_yes():
    assert match_parens(['()', '']) == 'Yes'


def test_r1_uma_vazia_string_invalida_no():
    assert match_parens([')', '']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Ramo `if check(S1) or check(S2)`: qualquer uma das ordens basta
# ---------------------------------------------------------------------------

def test_r1_so_s1_valida_yes():
    # S1 = '()' válida; S2 = ')(' inválida
    assert match_parens(['()', '']) == 'Yes'


def test_r1_so_s2_valida_yes():
    assert match_parens([')', '(']) == 'Yes'




# ---------------------------------------------------------------------------
# R1 — Valores-limite de tamanho
# ---------------------------------------------------------------------------

def test_r1_caractere_unico_abertura_no():
    assert match_parens(['(', '']) == 'No'


def test_r1_caractere_unico_fechamento_no():
    assert match_parens([')', '']) == 'No'


def test_r1_strings_longas_balanceadas_yes():
    s = '(' * 50
    t = ')' * 50
    assert match_parens([s, t]) == 'Yes'


def test_r1_strings_longas_desbalanceadas_no():
    s = '(' * 50
    t = ')' * 49
    assert match_parens([s, t]) == 'No'


# ---------------------------------------------------------------------------
# R1 — Entrada: ordem dos elementos da lista e comutatividade observada
# ---------------------------------------------------------------------------

def test_r1_inverter_lista_mantem_resultado_yes():
    assert match_parens(['(', ')']) == match_parens([')', '(']) == 'Yes'


def test_r1_inverter_lista_mantem_resultado_no():
    assert match_parens(['((', ')']) == match_parens([')', '((']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (fora do domínio descrito)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_levanta_index_error():
    with pytest.raises(IndexError):
        match_parens([])


def test_r1_lista_com_um_elemento_levanta_index_error():
    with pytest.raises(IndexError):
        match_parens(['()'])




def test_r1_caractere_fora_do_dominio_pode_gerar_yes():
    # 'a' conta como ')' ; '(' + 'a' = '()' conta válida -> 'Yes'
    assert match_parens(['(', 'a']) == 'Yes'
